a <- pi/6
Q <- matrix(c(cos(a),sin(a),-sin(a),cos(a)),2)
stopifnot(max(abs(crossprod(Q)-diag(2)))<1e-12)
print(Q %*% c(2,0))
