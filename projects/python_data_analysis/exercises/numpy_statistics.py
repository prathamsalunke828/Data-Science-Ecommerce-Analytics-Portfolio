"""NumPy statistics practice on transaction revenues."""
import numpy as np

def summarize(values):
    values=np.asarray(values,dtype=float)
    return {"mean":float(np.mean(values)),"median":float(np.median(values)),"std":float(np.std(values)),"p95":float(np.percentile(values,95))}
if __name__=="__main__": print(summarize([10,20,30,40,50]))
