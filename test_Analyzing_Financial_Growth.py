import unittest
from Analyzing_Financial_Growth import financialGrowth

class test_Analyzing_Financial_Growth(unittest.TestCase):
    
    # base case
    # mixed number
    def test_mixedNums(self):
        testArray = [-3, -2, 0, 5, 6]
        expected = [0,4,9,25,36]
        newArray = financialGrowth(testArray)
        self.assertEquals(expected, newArray)
   
    
    #really negative mixed numbers
    def test_negativeNums(self):
        testArray = [-10, -9, 0, 5, 6,20]
        expected = [0,25,36,81,100, 400]
        newArray = financialGrowth(testArray)
        self.assertEquals(expected, newArray)
   
    
    # positive numbers
    def test_positiveNums(self):
        testArray = [7, 14, 21, 28, 25]
        expected = [49,196, 441,784,625]
        newArray = financialGrowth(testArray)
        self.assertEquals(expected, newArray)
   
    
    ##edge
    # all negs

    def test_AllNegs(self):
        testArray = [-10, -9, -8, -7, -6, -5, -4, -3, -2, -1]
        expected = [1, 4,9, 16, 25, 36, 49, 64,81, 100]
        newArray = financialGrowth(testArray)
        self.assertEquals(expected, newArray)
   
    
    ##  empty
    def test_empty(self):
        testArray = []
        expected = []
        newArray = financialGrowth(testArray)
        self.assertEquals(expected, newArray)
   
    
    ## one val
    def test_mixednums(self):
        testArray = [-3]
        expected = [9]
        newArray = financialGrowth(testArray)
        self.assertEquals(expected, newArray)
   
    

if __name__=="__main__":
    unittest.main()