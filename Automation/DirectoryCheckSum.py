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

def FindDuplicate(DirectoryName):
    Ret=False

    Ret=os.path.exists(DirectoryName)

    if Ret==False:
        print("Path is Invalid")
        return
    
    Ret=os.path.isdir(DirectoryName)

    if Ret==False:
        print("It is not Directory")
        return
    

    for Foldername,SubFolder,Filename in os.walk(DirectoryName):
        for fname in Filename:
            fname=os.path.join(Foldername,fname)

        CheckSum=CalculateCheckSum(fname)
        
        print(f"{fname}:{CheckSum}")






def main():
    FindDuplicate("Marvellous")
    
if __name__=="__main__":
    main()