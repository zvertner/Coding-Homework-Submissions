#!/usr/bin/env python3
"""
DNA Sequence Analyzer

Analyzes DNA sequences using STR patterns to identify individuals.
Usage: python dna_sequence_analyzer.py sequence.txt database.csv

Author: Zachary Vertner
Date: 2024
"""

from csv import reader, DictReader
from sys import argv

def main():
    """
    Analyzes DNA sequence against database to find matches.
    
    Reads sequence file and database, analyzes STR patterns,
    and identifies matching individuals.
    """
    if len(argv) != 3:
        print("ERROR: dna.py sequence.txt database.csv")
        print("Usage: python dna_sequence_analyzer.py <sequence_file> <database_file>")
        exit(1)

    # Read database
    with open(argv[2]) as database_file:
        database_reader = reader(database_file)
        header = next(database_reader)
        database = list(database_reader)

    # Read DNA sequence
    with open(argv[1]) as dnafile:
        dna_sequence = dnafile.read().strip()

    # Analyze STR patterns
    sequences = {}
    for str_name in header[1:]:
        str_length = len(str_name)
        max_count = 0
        temp_count = 0

        for i in range(len(dna_sequence)):
            while temp_count > 0:
                temp_count -= 1
                continue

            if dna_sequence[i: i + str_length] == str_name:
                temp_count = 1

                while dna_sequence[i - str_length: i] == dna_sequence[i: i + str_length]:
                    temp_count += 1
                    i += str_length

            if temp_count > max_count:
                max_count = temp_count

        sequences[str_name] = max_count

    # Find matches in database
    with open(argv[2], newline='') as database_file:
        people = DictReader(database_file)
        for person in people:
            match = 0

            for str_name in sequences:
                if sequences[str_name] == int(person[str_name]):
                    match += 1

            if match == len(sequences):
                print(person['name'])
                exit(0)

        print("No match")

if __name__ == "__main__":
    main()
