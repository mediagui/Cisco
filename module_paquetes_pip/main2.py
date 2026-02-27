from sys import path
path.append('../packages')

import extra.iota
import extra.good.best.sigma as sig
from extra.good.best.tau import funcT

path.append('../packages/extrapack.zip')
import extra.good.alpha as alp


print(extra.iota.FunI())


print(sig.funcS())
print(funcT())

print(alp.FunA())
