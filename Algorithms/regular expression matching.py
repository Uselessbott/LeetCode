class Solution(object):
    def isMatch(self, s, p):
        if not p:
            return not s
        fm = False 
        if s:
            if (p[0]==s[0] or p[0]=='.'):
                fm=True
        if len(p)>=2 and p[1] == "*":
            skip = self.isMatch(s,p[2:])
            use = fm and self.isMatch(s[1:],p)
            return skip or use
        else:
            return fm and self.isMatch(s[1:], p[1:])
