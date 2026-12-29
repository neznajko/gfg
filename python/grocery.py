################################################################
################################################################
################################################################
# Maximum Days to Buy Grocery Items
################################################################
# You are planning to buy     n different grocery items from the
# market, and you have a budget         constraint for each item.
# Specifically, you are given an array budget[] of size n, where
# budget[i] represents the maximum amount   you can spend on the
# ith item.
################################################################
# There are two shops in the  market, and each shop provides the
# same set of n grocery items but at different prices. Given two
# arrays, cost1[] and cost2[], each of size n, where:
# - cost1[i] is the price of the ith item in the first shop,
# - cost2[i] is the price of the ith item in the second shop
################################################################
# You can buy an item multiple   times, all items must be bought
# in the same quantity. That is,  if you decide to buy an item x
# times, then every other item must     also be bought exactly x
# times from that shop.
################################################################
# Determine the maximum number of days       you can stock up on 
# grocery items, considering that each day you     need to buy n 
# different items and for each item i, the total   cost does not 
# exceed budget[i].
################################################################
# Examples:
# Input: budget[] = [500, 200, 2000, 1000],
#        cost1[]  = [200,  50,  500,  200],
#        cost2[]  = [100, 100,  400,  500]
# Output: 3
# Explanation: Optimally, we buy each item twice from shop1, and
# then buy each item from shop2 single time, to stock up on
# grocery items for 3 days, within the budget.
#
# Input: budget[] = [1000, 1000, 500, 200],
#        cost1[]  = [ 100,  100, 100, 100],
#        cost2[]  = [ 100,  200,  50 , 50]
# Output: 4
# Explanation: Optimally, we buy all the items 4 times from the
# shop2, to stock up on grocery items for 4 days, within the
# budget.
#
# Input: budget[] = [100, 220, 150],
#        cost1[]  = [100, 200, 200],
#        cost2[]  = [100, 250, 100]
# Output: 0
# Explanation: It is not possible to buy grocery items from any
# shop, within the budget limit.
################################################################
# Constraints:
# 1 ≤ budget.size() ≤ 1e5
# 0 ≤ budget[i], cost1[i], cost2[i] ≤ 1e6
# cost1.size() = budget.size()
# cost2.size() = budget.size()
# Cost of at least one item in both shops is non-zero.
################################################################
################################################################
################################################################
################################################################
from math import inf
################################################################
# b - budget                                 q - number of items
# c - cost                                  r - remaining budget
def buy( b, c ):
    """"""
    n = len( b )
    q = inf
    for i in range( n ):
        if c[i] > 0: q = min( q, b[i]//c[i] )
    r = b[:]
    for i in range( n ):
        r[i] -= q * c[i]
    return q,r
##############################################################>>
#                                                  
def shopping( b, c1, c2 ):
    """"""
    q1,r = buy( b, c1 )
    q2,_ = buy( r, c2 )
    return q1 + q2
################################################################
class Solution:
    def stockUp( self, b, c1, c2 ):
        return max( shopping( b, c1, c2 ),
                    shopping( b, c2, c1 ))
################################################################
if __name__ == '__main__':
    print( Solution().stockUp (
        [100,220,150],
        [100,200,200],
        [100,250,100]
    ))
################################################################
################################################################
# Test Cases Passed:                                 1115 / 1115
# Points Scored:                                           4 / 4
# Your Total Score:                                         1974 
# Time Taken:                                               0.68
