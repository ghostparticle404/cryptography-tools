from pathlib import Path
import sys,time
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'RSA'/'factorization'))
import fermat_factorization,pollard_rho,pollard_p_minus_1
for n in (299,8051,10403,1000036000099):
    for module in (fermat_factorization,pollard_rho,pollard_p_minus_1):
        start=time.perf_counter(); result=module.factor(n); elapsed=time.perf_counter()-start
        print(n,module.__name__,result,f'{elapsed:.6f}s')
