from pathlib import Path
import re,shutil
d=Path('../tmp/runtime/pnt')
src=d/'PrimeNumberTheoremAnd'
mods=['Sobolev','Fourier','Defs','Mathlib.Algebra.Notation.Support','Mathlib.Analysis.Asymptotics.Asymptotics','Mathlib.Analysis.SpecialFunctions.Log.Basic','SmoothExistence','Wiener','Consequences']
def name(m):return 'PNT'+m.split('.')[-1]
for m in mods:
 s=(src/(m.replace('.','/')+'.lean')).read_text()
 if m=='Wiener':
  s=s[:s.index('section auto_cheby')]
  s=s[:s.index('@[blueprint "prelim-decay-2"')]+s[s.index('lemma decay_bounds_key'):]
 if m=='Consequences':s=s[:s.index('theorem chebyshev_asymptotic_finsum')]
 s=re.sub(r'^import Architect\n','',s,flags=re.M)
 s=re.sub(r'^blueprint_comment /--.*?-/','',s,flags=re.M|re.S)
 s=re.sub(r'^@\[blueprint.*?\]\s*\n(?=(?:private |noncomputable |protected )?(?:theorem|lemma|def|abbrev|instance|structure|class|example|alias|@\[))','',s,flags=re.M|re.S)
 for t in mods:s=s.replace('import PrimeNumberTheoremAnd.'+t,'import '+name(t))
 assert 'sorry' not in s and 'blueprint' not in s,m
 head='-- Adapted from the PrimeNumberTheoremAnd contributors (Apache-2.0).\n-- https://github.com/AlexKontorovich/PrimeNumberTheoremAnd/tree/'+(d/'SOURCE').read_text()+'\n-- Source: '+m+'. Lean Architect metadata removed, imports renamed.\n-- Only the elementary PNT chain is retained. See PNT-LICENSE.txt.\n'
 Path(name(m)+'.lean').write_text(head+s)
shutil.copyfile(d/'LICENSE','PNT-LICENSE.txt')
