distance <- function(a,b) {
  stopifnot(is.numeric(a),is.numeric(b),
            length(a)==length(b),
            all(is.finite(c(a,b))))
  sqrt(sum((a-b)^2))
}
print(distance(c(1,2),c(4,6)))
# Deliberate error: uncomment to investigate
# distance(c(1,2),c(4,6,8))
