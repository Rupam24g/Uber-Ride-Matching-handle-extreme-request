"""Synthetic ride matching burst simulation; not production Uber data."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd

def simulate(n_requests: int, n_drivers: int, seed: int, radius_km: float):
    rng=np.random.default_rng(seed)
    # Local Cartesian kilometre plane centred on an illustrative city zone.
    requests=pd.DataFrame({
        "request_id":np.arange(n_requests),
        "arrival_second":rng.integers(0,60,n_requests),
        "x_km":rng.uniform(-8,8,n_requests),
        "y_km":rng.uniform(-8,8,n_requests),
    }).sort_values(["arrival_second","request_id"]).reset_index(drop=True)
    drivers=pd.DataFrame({
        "driver_id":np.arange(n_drivers),
        "x_km":rng.uniform(-8,8,n_drivers),
        "y_km":rng.uniform(-8,8,n_drivers),
        "available":True,
    })
    assigned=[]
    for row in requests.itertuples(index=False):
        available=drivers[drivers["available"]]
        if available.empty:
            assigned.append((row.request_id,None,None))
            continue
        dx=available["x_km"].to_numpy()-row.x_km
        dy=available["y_km"].to_numpy()-row.y_km
        dist=np.sqrt(dx*dx+dy*dy)
        within=np.flatnonzero(dist<=radius_km)
        if len(within)==0:
            assigned.append((row.request_id,None,None))
            continue
        # Nearest eligible driver; single-process simulation makes assignment atomic.
        best_local=within[np.argmin(dist[within])]
        driver_index=available.index[best_local]
        driver_id=int(drivers.loc[driver_index,"driver_id"])
        drivers.loc[driver_index,"available"]=False
        assigned.append((row.request_id,driver_id,float(dist[best_local])))
    matches=pd.DataFrame(assigned,columns=["request_id","driver_id","pickup_distance_km"])
    result=requests.merge(matches,on="request_id",how="left")
    result["matched"]=result["driver_id"].notna()
    return result

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--requests",type=int,default=1000)
    p.add_argument("--drivers",type=int,default=350)
    p.add_argument("--seed",type=int,default=7)
    p.add_argument("--radius-km",type=float,default=4.0)
    p.add_argument("--output",type=Path,default=Path("outputs"))
    a=p.parse_args()
    if a.requests<1 or a.drivers<0 or a.radius_km<=0: p.error("requests >= 1, drivers >= 0 and radius-km > 0 required")
    a.output.mkdir(parents=True,exist_ok=True)
    df=simulate(a.requests,a.drivers,a.seed,a.radius_km)
    df.to_csv(a.output/"request_matches.csv",index=False)
    summary={
        "requests":len(df),"drivers_available_initially":a.drivers,
        "matched_requests":int(df["matched"].sum()),
        "unmatched_requests":int((~df["matched"]).sum()),
        "match_rate":float(df["matched"].mean()),
        "mean_pickup_distance_km":float(df["pickup_distance_km"].mean()) if df["matched"].any() else None,
        "scenario":"synthetic; generated coordinates and greedy nearest-available matching",
    }
    pd.Series(summary,name="value").to_csv(a.output/"summary.csv",header=True)
    print(summary)
if __name__=="__main__": main()
