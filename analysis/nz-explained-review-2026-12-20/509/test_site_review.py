"""Run python3 -B test_site_review.py offline beside site_review.py."""
import unittest
from datetime import date
from shapely import box, Point
from shapely.geometry import mapping
from site_review import assess, extent, localday

def pair(g):
    def tile(stamp):
        return {'source_url':'synthetic', 'capture':{'start':stamp, 'end':stamp}}
    return {'geometry':mapping(g), 'earlier':tile('2020-01-01T11:00:00Z'),
            'later':tile('2021-01-01T11:00:00Z')}


class Test(unittest.TestCase):
    def read(self, pieces, event=None, truncate=False):
        meta = dict(truncated=truncate, matched=len(pieces), excluded_missing_capture=0,
                    excluded_overlapping_capture=0, items_inspected=[2, 2])
        return assess(dict(meta=meta, results=list(map(pair, pieces))),
                      Point(1, 1), box(0, 0, 2, 2), event)
    def test_seam(self):
        row = self.read([box(0,0,.8,2), box(.8,0,2,2)])
        self.assertTrue(row['first_misses_hit'])
        self.assertEqual((row['window'],row['timing']),('full','unknown'))
    def test_partial(self):
        row = self.read([box(.8,0,2,2)])
        self.assertTrue(row['centre'])
        self.assertEqual(row['window'],'partial')
    def test_gap(self):
        row = self.read([box(0,0,.8,2)])
        self.assertFalse(row['centre'])
    def test_empty(self):
        self.assertEqual(self.read([])['window'],'no_pair')
    def test_truncated(self):
        with self.assertRaises(ValueError):
            self.read([box(0,0,2,2)],truncate=True)
    def test_civil_date(self):
        self.assertEqual(localday('2020-01-01T11:00:00Z'),date(2020,1,2))
        for day, status in [('2020-01-02','not_bracketed'),('2020-01-03','bracketed'),
                            ('2021-01-02','not_bracketed')]:
            self.assertEqual(self.read([box(0,0,2,2)],date.fromisoformat(day))['timing'],status)
    def test_extent(self):
        p, w = Point(1,1), box(0,0,2,2)
        self.assertEqual(extent([],p,w),'unknown')
        self.assertEqual(extent([w],p,w),'contained')
        self.assertEqual(extent([box(4,4,5,5)],p,w),'point_mismatch')
        self.assertEqual(extent([w,box(4,4,5,5)],p,w),'extends_outside')
        self.assertEqual(extent([p],p,w),'invalid')


if __name__ == '__main__':
    unittest.main()
