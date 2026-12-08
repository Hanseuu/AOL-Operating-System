ln notes.txt backup.txt      # hard link
ln -s notes.txt latest       # symbolic link
rm notes.txt
head -1 backup.txt           # still works
cat latest                   # dangling link