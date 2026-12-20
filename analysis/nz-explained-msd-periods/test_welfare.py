import unittest
from welfare import grant_bounds,case_balance,cohort_rate,overlap,outcome_gap,screen,window_gap

class WelfareChecks(unittest.TestCase):
    def test_periods(self):
        self.assertTrue(window_gap('500.49',[100]*5)[1])
        self.assertFalse(window_gap('500.49',[100])[1])
        self.assertTrue(window_gap(100,[100])[1])
        self.assertIsNone(window_gap(100,['S']))
    def test_suppressed_and_zero(self):
        for val in ('S','','0'):
            self.assertNotIn('per_grant',grant_bounds(300,val,'RR3',21))
        self.assertEqual(grant_bounds('1',0,'RR3')['status'],'check_zero')
    def test_outward_rounding(self):
        x=grant_bounds(106,9,'RR3',21)
        self.assertEqual([x['per_grant_low'],x['per_grant_high'],x['scenario_min_per_grant_night']],['9.63','15.15','0.45'])
    def test_unknown_and_flags(self):
        for flag in ('false','0',None):
            self.assertEqual(cohort_rate(100,10,45,20,25,same_cohort=flag),'TBC')
            self.assertEqual(outcome_gap(30,50,comparable=flag),'TBC')
        for hidden in ('S','TBC','',None):
            self.assertEqual(grant_bounds(hidden,6,'RR3'),{'status':'unavailable'})
            self.assertEqual(grant_bounds(106,hidden,'RR3'),{'status':'unavailable'})
    def test_no_mixed_or_malformed(self):
        for n in (-1,7,3.1):
            with self.assertRaises(ValueError):grant_bounds(1,n,'RR3')
        with self.assertRaises(ValueError):grant_bounds(1,12,'unknown')
        row=dict(source='demo',row='1',period='Q1',supplier='x',granted=100,grants=3,rounding='RR3',max_nights='')
        with self.assertRaises(ValueError):list(screen([row,row]))
    def test_stocks(self):
        self.assertEqual(case_balance(None,75,61,None),'TBC')
        self.assertEqual(case_balance(10,6,4,11,2,3),0)
    def test_debt(self):
        self.assertEqual(cohort_rate(100,10,45,20,25,same_cohort=True),'50.00')
        self.assertEqual(cohort_rate(100,10,45,20,25,same_cohort=False),'TBC')
        self.assertEqual(cohort_rate(100,10,45,20,26,same_cohort=True),'TBC')
    def test_outcomes(self):
        self.assertEqual(outcome_gap(30,50,comparable=True),-20)
        self.assertEqual(outcome_gap(30,50,comparable=False),'TBC')
    def test_stay_windows(self):
        self.assertEqual(overlap('2024-01-01','2024-01-07','2024-01-07','2024-01-08'),0)
        self.assertEqual(overlap('2024-01-01','2024-01-08','2024-01-07','2024-01-08'),1)
        self.assertEqual(overlap('2022-03-10',None,'2023-07-01','2024-07-01'),'TBC')
    def test_uninformative_matches(self):
        from periods import compare
        release = dict(a=500, b=100, c=100, d=900, e="S", f=200)
        series = dict(a=[100]*5, b=[0,0,0,0,100], c=[100]*5,
                      d=[100]*5, e=[100]*5, g=[100]*5)
        self.assertEqual(compare(release, series), dict(matched=5, may_only=1,
                         july_only=1, five_only=1, both=1, one_only=1,
                         neither=1, unavailable=1))
    def test_no_alias_join(self):
        from periods import index
        with self.assertRaises(ValueError):
            index([("Group A", 1), (" Group A ", 2)])
        self.assertEqual(len(index([("A", 1), ("a", 1)])), 2)
    def test_precision_boundary(self):
        self.assertTrue(window_gap("502.50", [100]*5)[1])
        self.assertFalse(window_gap("502.51", [100]*5)[1])

if __name__=='__main__':
    unittest.main()
