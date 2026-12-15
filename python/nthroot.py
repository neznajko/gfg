################################################################
# Nth Root of M
################################################################
# You are given 2 numbers n and m, the task is to find n√m (nth
# root of m). If the root is not integer then return -1.
#############################################        ###########
# Examples:                          ######  #######    #### ###
# Input: n = 3, m = 8                ###### ######### #   ### ##
# Output: 2                          ##### ###   ###   ###   ###
# Input: n = 3, m = 9                ###### ### ######  ########
# Output: -1                         ####### ########  #########
# Input: n = 4, m = 16               ####### #####    ##########
# Output: 2                          #####    #### #############
#########################################        #  ############
# Constraints:
# 1 ≤ n ≤ 9
# 0 ≤ m ≤ 20
################################################################
# 2.2.39. A pipe of radius r is filled with a porous material of
# density ρ0. A piston acted upon by a constant force F moves
# inside the pipe and compresses the material to density ρ. At
# what speed does the piston move if the compression of the
# material occurs abruptly—that is, a boundary moves along the
# pipe at some velocity, to the right of which the density of
# the material is ρ and to the left of which it is ρ0? At the
# initial moment, this boundary coincides with the surface of
# the piston.
#
# In my humble opinion that's a * problem, but anyway in the lab
# system the picture looks smth like thus:
#          +------------++
# t = 0    |;;;;;;;;;;;;// Here ; and # are the materials with
#          +------------++ densities ρ₀ and ρ and | and // are 
# t = τ    +----------++   the end of the pipe and the piston 
#          |;;;;;;;###//   respectively. So we look from the 
#          +----------++   point of view of the boundary in 
# t = τ+dτ +--------++     betveen:
#          |;;;;####//               x      y
#          +--------++     τ:    ;;;;;;;;#######
# t = T    +-----++        τ+dτ:   ;;;;;;########
#          |#####//                 x-dx   y+dy
#          +-----++        Now here we make the not very obvious
#                          assumption that the materials ; and #
# are moving with constant velocities say υ and u as a whole with
# values jumping abruptly at the boundary, the momentum and the
# mass of the system are:
# P = ρ₀Sxυ + ρSyυ
# M = ρ₀Sx + ρSy, where S := πr², from here using the fact that
# dP/dt = F and dM/dt = 0 we get:
# C = ρu² - ρ₀υ²           
# -ρ₀υ + ρu = 0, with C := F/S
# in the lab system the pipe end | has velocity nil so the
# piston will have lab velocity u - υ, after long thinking we
# can get for the value of v := u - υ:
# v² = F(ρ - ρ₀)/πr²ρρ₀
################################################################
# 29. A family has two children. Let C be a characteristic that
# a child can have, and assume that each child has characteristic
# C with probability p, independently of each other and of gender.
# For example, C could be the characteristic “born in winter” as
# in Example 2.2.7. Under the assumptions of Example 2.2.5, show
# that the probability that both children are girls given that at
# least one is a girl with characteristic C is 2-p/4-p. Note that
# this is 1/3 if p = 1 (agreeing with the first part of Example
# 2.2.5) and approaches 1/2 from below as p → 0 (agreeing with
# Example 2.2.7).
#
#  A - at least one child is a girl with characteristic C
#  g - girl, G - girl with C
#  b - boy,  B - boy with C
#
# Ω = { gg gG gb gB
#       Gg GG Gb GB
#       bg bG bb bB
#       Bg BG Bb BB }
# A = {    gG
#       Gg GG Gb GB 
#          bG
#          BG       }
# P(gg) = P(gb) = P(bg) = P(bb) = (1-p)^2/4
# P(gG) = P(bG) = P(bB) = ... = p(1-p)/4
# P(GG) = P(BG) = ... = p^2/4
#
# P(A) = 4p(1-p)/4 + 3p^2/4
# P(2 girls ∩ A) = 2p(1-p)/4 + p^2/4
#
# p/4( 2(1-p) + p )    2 - p
# ------------------ = -----
# p/4( 4(1-p) + 3p )   4 - p
class Solution:
    def nthRoot( self, n, m ):
        if m == 0: return 0
        l, u = 1, m
        while l <= u:
            y = (l + u)// 2
            p = y ** n
            if p == m: return y
            if p < m:
                l = y + 1
            else:
                u = y - 1
        return -1
################################################################
# 彼女はジャケットを着て、家を出ました。
# Kanojo wa jaketto o kite, ie o demashita.
# 黒猫は彼女が来るのを静かに待っている。
# Kuro neko wa kanojo ga kuru no o shizuka ni matte iru.
################################################################
if __name__ == '__main__':
    n, m = map( int, input().split( ))
    print( Solution().nthRoot( n, m ))
################################################################
# 5. (a) Which of [O], [1], [2], [3] is equal to [5^2000] in Z4?
#    [Hint: 5 = 1 (mod 4); use Theorems 2.2 and 2.3.]
#    5^2000 = 5*5^1999, 5^1999 := x( mod 4 ), then
#    5^2000 = 1*x( mod 4 ) = x( mod 4 ) = ... = 1( mod 4 ), zo
#    [1] = [5^2000]
#    (b) Which of [O], [1], [2], [3], [4] is equal to [4^2001]
#    in Z5?
#    4 = 0*5 + 4, 4 = 4( mod 5 ), zo [4] is the ans
################################################################
# Test Cases Passed:                                   100 / 100
# Points Scored:                                           4 / 4
# Your Total Score:                                         1970 
# Time Taken:                                               0.03
################################################################
