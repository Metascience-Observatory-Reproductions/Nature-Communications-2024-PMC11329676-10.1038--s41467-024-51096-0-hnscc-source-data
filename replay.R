# Replay in base R: for each seed, set.seed() once and draw the blocks of blocks.csv in stream order
# with runif(n, min, max), skipping the draws no block uses; compare every cell with the transcription
# of Source Data.xlsx (PMC11329676-hnscc-source-data.csv), written the way the block's cells are written:
#   "15 digits": sprintf("%.15g");  "11 chars": Excel General in 11 characters, 10 - (integer digits) decimals.
# Run: Rscript replay.R   (last line: "N of N ...")

pub <- read.csv("PMC11329676-hnscc-source-data.csv", colClasses = "character", encoding = "UTF-8")
key <- paste(pub$sheet, pub$cell, sep = "!")
value_text <- setNames(pub$value, key)
blocks <- read.csv("blocks.csv", colClasses = "character", encoding = "UTF-8")

sig_digits <- function(t) nchar(sub("^0+", "", gsub("[-.]", "", sub("[eE].*$", "", t))))
cells_of <- function(rng) {
  m <- regmatches(rng, regexec("^([A-Z]+)([0-9]+):[A-Z]+([0-9]+)$", rng))[[1]]
  paste0(m[2], seq(as.integer(m[3]), as.integer(m[4])))
}

n_ok <- 0; n_all <- 0
for (seed in unique(blocks$seed)) {
  b <- blocks[blocks$seed == seed, ]
  b <- b[order(as.integer(b$first_draw)), ]
  set.seed(as.integer(seed))
  pos <- 0
  for (i in seq_len(nrow(b))) {
    first <- as.integer(b$first_draw[i]); n <- as.integer(b$n[i])
    if (first > pos) invisible(runif(first - pos))          # draws no block uses
    x <- runif(n, as.numeric(b$min[i]), as.numeric(b$max[i]))
    pos <- first + n
    cells <- paste(b$sheet[i], cells_of(b$cells[i]), sep = "!")
    txt <- value_text[cells]
    if (max(sig_digits(txt)) > 10) {
      written <- as.numeric(sprintf("%.15g", x))
    } else {
      written <- as.numeric(sprintf("%.*f", 10L - nchar(as.character(trunc(abs(x)))), x))
    }
    ok <- written == as.numeric(txt)
    if (any(!ok)) cat("MISMATCH", b$block[i], cells[!ok], "\n")
    n_ok <- n_ok + sum(ok); n_all <- n_all + n
  }
  cat(sprintf("set.seed(%s): %d blocks drawn in stream order\n", seed, nrow(b)))
}
cat(sprintf("%d of %d Source Data cells reproduced in R (runif after set.seed(42) / set.seed(123))\n", n_ok, n_all))
if (n_ok != n_all) quit(status = 1)
