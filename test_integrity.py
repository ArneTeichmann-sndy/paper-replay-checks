import unittest
from integrity import fixture, ledger, prefix_check

class Integrity(unittest.TestCase):
    def test_clean(self):
        self.assertEqual(ledger(fixture()),[])
        self.assertEqual(prefix_check(lambda x:x,[1,5,4]),[])

    def test_future(self):
        self.assertEqual([x['index'] for x in prefix_check(lambda x:x[1:]+x[-1:],[3,8,2])],[0,1])

    def test_duplicate(self):
        self.assertEqual(ledger(fixture()*2)[0]['rule'],'duplicate_fill')


def make(field,value,rule):
    def test(self):
        rows = fixture()
        rows[1][field] = value
        self.assertIn(rule,[e['rule'] for e in ledger(rows)])
    return test

for field,value,rule in [('fill',1,'same_or_earlier_bar'),('fill',0,'out_of_order'),('qty',-3,'negative_position'),
                         ('fee','-1','invalid_amount'),('cash','1000.65','cash_mismatch'),('qty',200,'cash_deficit')]:
    setattr(Integrity,'test_'+rule,make(field,value,rule))
