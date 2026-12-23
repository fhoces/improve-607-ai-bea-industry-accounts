"""The two estimators on one outcome.
imputation(): Borusyak, Jaravel and Spiess (2024): industry and year effects fitted on the untreated observations only,
              the effect is the mean of actual minus predicted over the treated observations.
two_way():    regression on the interaction with industry and year effects, standard error clustered by sector
              (small-sample factor G/(G-1) x (N-1)/(N-K); industry effects are nested in sectors and not counted in K)."""
import numpy as np

def imputation(d, y, top="top2022"):
    Y = d.pivot(index="industry", columns="year", values=y)
    T = (d.pivot(index="industry", columns="year", values=top) * d.pivot(index="industry", columns="year", values="post")).to_numpy() == 1
    Y = Y.to_numpy(float); n, t = Y.shape
    i, j = np.where(~T)
    X = np.zeros((len(i), n + t)); X[np.arange(len(i)), i] = 1; X[np.arange(len(i)), n + j] = 1
    b = np.linalg.lstsq(X, Y[i, j], rcond=None)[0]
    gap = Y - (b[:n, None] + b[None, n:])
    return gap[T].mean(), int(T.sum())

def demean(M):
    return M - M.mean(1, keepdims=True) - M.mean(0, keepdims=True) + M.mean()

def two_way(d, y, top="top2022"):
    p = lambda c: d.pivot(index="industry", columns="year", values=c)
    Y = p(y).to_numpy(float); D = (p(top) * p("post")).to_numpy(float)
    sec = d.drop_duplicates("industry").set_index("industry").sector.reindex(p(y).index).to_numpy()
    y2, x = demean(Y), demean(D)                         # exact for a balanced panel
    b = (x * y2).sum() / (x * x).sum(); e = y2 - b * x
    N, t = Y.size, Y.shape[1]; G = len(set(sec)); K = 1 + t  # slope, constant, t - 1 year effects
    meat = sum(((x * e)[sec == s].sum()) ** 2 for s in set(sec))
    se = np.sqrt(meat * G / (G - 1) * (N - 1) / (N - K)) / (x * x).sum()
    return dict(b=b, se=se, const=Y.mean() - b * D.mean(), r2=1 - (e ** 2).sum() / ((Y - Y.mean()) ** 2).sum(), N=N, G=G)
