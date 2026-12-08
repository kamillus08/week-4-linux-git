| mkdir -p dev_sandbox/docs dev_sandbox/src dev_sandbox/assets` | Created the root `dev_sandbox` folder along with the `docs`, `src`, and `assets` subdirectories. 
| cd dev_sandbox | Made no changes on disk; changed the active shell working directory to `dev_sandbox`. 
| echo "# Title" > README.md | Created `README.md` on disk and wrote the title line to it. 
| echo "Second line" >> README.md | Appended a second line of text to the end of `README.md` without overwriting existing content.  
| cp docs/notes.txt assets/notes_backup.txt | Created a duplicate of `docs/notes.txt` inside the `assets` folder named `notes_backup.txt`. 
| touch draft.txt | Created an empty 0-byte file named `draft.txt` in the current directory. 
| rm draft.txt | Permanently deleted `draft.txt` from the disk. 
| mkdir old | Created a new empty directory named `old`. 
| touch old/temp.txt | Created an empty file named `temp.txt` inside the `old` directory. 
| rm -r old | Recursively deleted the `old` directory and `temp.txt` inside it from the disk. 
| ls -R | Made no changes on disk; listed all directories and files recursively to verify the final state.

