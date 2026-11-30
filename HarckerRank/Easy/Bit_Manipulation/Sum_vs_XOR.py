#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'sumXor' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts LONG_INTEGER n as parameter.
#

def sumXor(n):
    # Write your code here
    count=1
    n_binary=bin(n)
    print(n_binary)
    string_nbin=str(n_binary)
    string_nbin=string_nbin[2:]
    print("string_nbin is",string_nbin)
    if n==0:
        return 1
    for _ in string_nbin:
        if _=='0':
            count*=2
            print("current count is",count)
    
    return count

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    result = sumXor(n)

    fptr.write(str(result) + '\n')

    fptr.close()
