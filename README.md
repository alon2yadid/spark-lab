# Apache Spark Lab (AWS EMR)

PySpark lab exercises executed on an AWS EMR cluster (`m5.large` instances in `us-east-1`) using Project Gutenberg text files (`1399-0.txt`, `2600-0.txt`, and `5000-0.txt`) stored in HDFS (`/user/hadoop/gutenberg`) and Amazon S3 (`s3a://alon-yadid-381492056974/*`).

## Repository Contents

### Scripts
- `spark-word-count-repartition.py` — Repartitions input RDDs to 5 partitions (`repartition(5)`) and prints top words.
- `spark-word-count-distinct.py` — Caches aggregated word counts with `.cache()` before filtering (`len(word) > 5`), computes total distinct words (`77928`), and prints top words.
- `spark-word-count-longest-word.py` — Uses `.reduce()` with a helper (`clean_alpha_word`, stripping trailing `,` and `.` and checking `.isalpha()`) to find the longest alphabetic word (`straightforwardness`, length `19`).
- Exercise 5 (`count_words_in_line`) — Maps lines with `count_words_in_line(line)` (`len(line.split(" "))`) and reduces to find the line with the maximum word count (`51` words).

### Screenshots
- `Exercise 1.png` — Spark History Server / task execution showing 5 partitions/tasks from `repartition(5)`.
- `Exercise 2.png` — Terminal output showing the top words and total distinct words (`77928`).
- `Exercise 3.png` — Spark History Server Stage 0 **DAG Visualization** reading from `s3a://alon-yadid-381492056974/*`.
- `Exercise 4.png` — Terminal output showing the longest alphabetic word (`straightforwardness`, length `19`).
- `Exercise 5.png` — Terminal output showing the maximum words in a line (`51`) and the corresponding line.
