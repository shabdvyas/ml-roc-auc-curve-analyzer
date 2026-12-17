"""Compute ROC curve points, AUC, and the best Youden threshold from scores."""
def roc_points(y,scores):
    thresholds=sorted(set(scores),reverse=True)+[min(scores)-1e-9]; pts=[]
    P=sum(y); N=len(y)-P
    for t in thresholds:
        tp=sum(1 for a,s in zip(y,scores) if s>=t and a==1); fp=sum(1 for a,s in zip(y,scores) if s>=t and a==0)
        pts.append((t,fp/N,tp/P))
    return pts
def auc(pts):
    ordered=sorted((fpr,tpr) for _,fpr,tpr in pts); area=0
    for (x1,y1),(x2,y2) in zip(ordered,ordered[1:]): area+=(x2-x1)*(y1+y2)/2
    return area
def best_threshold(pts): return max(pts,key=lambda p:p[2]-p[1])
def main():
    y=[1,1,1,1,1,0,0,0,0,0,1,0]
    scores=[0.95,0.88,0.76,0.62,0.41,0.70,0.55,0.35,0.22,0.10,0.81,0.48]
    pts=roc_points(y,scores)
    print("threshold  FPR   TPR")
    for t,fpr,tpr in pts: print(f"{t:9.2f} {fpr:.3f} {tpr:.3f}")
    print(f"AUC={auc(pts):.3f}")
    t,fpr,tpr=best_threshold(pts); print(f"Best Youden threshold={t:.2f} TPR={tpr:.3f} FPR={fpr:.3f} J={tpr-fpr:.3f}")
if __name__=="__main__": main()
