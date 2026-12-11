import sys
import os
import hashlib

def CalculateCheckSum(fileName):
    fobj=open(fileName,"rb")

    hobj=hashlib.md5()

    Buffer=fobj.read(1024)

    while(len(Buffer)>0):
        hobj.update(Buffer)
        Buffer=fobj.read(1024)

    fobj.close()

    return hobj.hexdigest()


def main():

    Ret=CalculateCheckSum("Demo.txt")
    print(f"checksum of file :{Ret}")
    
if __name__=="__main__":
    main()