import sys
from pyspark import SparkContext, SparkConf

def count_words_in_line(line):
    return len(line.split(" "))

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: wordcount <input_folder>", file=sys.stderr)
        sys.exit(-1)

    conf = SparkConf().setAppName("python-word-count")
    sc = SparkContext(conf=conf)

    text_file = sc.textFile("s3a://" + sys.argv[1])
    line_counts = text_file.map(lambda line: (count_words_in_line(line), line))
    max_line = line_counts.reduce(lambda a, b: a if a[0] >= b[0] else b)
    print("--------------------------------------------")
    print("Max words in a line:", max_line[0])
    print("Line:", max_line[1])
    print("--------------------------------------------")
