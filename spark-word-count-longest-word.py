import sys
from pyspark import SparkContext, SparkConf

def clean_alpha_word(word):
    cleaned = word.rstrip(",.")
    if cleaned and cleaned.isalpha():
        return cleaned
    return ""

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: wordcount <input_folder>", file=sys.stderr)
        sys.exit(-1)

    conf = SparkConf().setAppName("python-word-count")
    sc = SparkContext(conf=conf)

    text_file = sc.textFile("s3a://" + sys.argv[1])

    longest_word = text_file.flatMap(lambda line: line.split(" ")) \
        .map(clean_alpha_word) \
        .filter(lambda w: len(w) > 0) \
        .reduce(lambda a, b: a if len(a) >= len(b) else b)

    print("--------------------------------------------")
    print("Longest alphabetic word:", longest_word)
    print("Length:", len(longest_word))
    print("--------------------------------------------")