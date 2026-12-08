$ dumpe2fs -h disk.img | grep "^Free blocks"
Free blocks:              14319
$ debugfs -w -R "write film.bin film.bin" disk.img
Allocated inode: 12
$ dumpe2fs -h disk.img | grep "^Free blocks"
Free blocks:              9199
$ debugfs -R "testb 2065" disk.img
Block 2065 marked in use
$ debugfs -R "bd 2065" disk.img | head -1
0000  3fbf dfbc 2c4c a3b8 7cda 9bd1 5e6b f709  ?...,L..|...^k..
$ debugfs -w -R "rm film.bin" disk.img
$ dumpe2fs -h disk.img | grep "^Free blocks"
Free blocks:              14319
$ debugfs -R "testb 2065" disk.img
Block 2065 not in use
$ debugfs -R "bd 2065" disk.img | head -1
0000  3fbf dfbc 2c4c a3b8 7cda 9bd1 5e6b f709  ?...,L..|...^k..
