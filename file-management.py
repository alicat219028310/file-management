#--- FIle handling - My bucket list
#topics: open() | file modes real/write/add/close


#--- part 1: write your bucket list to a file
# "w" mode creats a file if it does not exist
#If the file already exists , "w" wipes the old content and starts fresh
file = open("bucket-list.txt", "w")
file.write("1. visit the eiffel tower \n")
file.write("2. learn to play the guitar \n")
file.write("code my own game \n")
file.close() # always close the file after writing in it
print("Bucket list saved to bucket-list.txt")

#---------part 2: read the full file
# "r" mode opens the file for reading only
#read() returns the entore content as on big string
file = open("bucket-list.txt", "r")
content = file.read()
print("\n =================== My bucket list")
print(content)
file.close

#-- part 3: Count the items----------
#readlines returns a list - one item per line 
#len() counts how many lines (item) are in the file
file = open("bucket-list.txt", "r")
lines = file.readlines()
print(f"You have {len(lines)} items in your bucket lsit")


#part4: add more items - append mode ------------------- 
# "a" mode appends the file and moves to the end.
# write() new adds new content after the existing content - nothing is deleted
file = open("bucket-list.txt", "a")
file.write("4. travel in japan")
file.write("5. run a 5k marathon")
file.close()
print("\n 2 more items added")


#part 5: read the updated file
file = open("bucket-list.txt", "r")
print("\n=========== updated bucket list=============")
print(file.read())
file.close()