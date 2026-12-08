## Task 1.1 – Research

Print the current working directory.
	> pwd 
List the contents of a directory, including hidden entries.
	>ls
	>ls -a	
Show permissions, sizes and modification dates in a listing.
	>ls -l
	>ls -lh
Change to the parent directory, to your home directory, and back to the previous directory.
	>cd ..
	>cd 
	>cd -
Create a directory, including all missing parents in one command.
	>mkdir -p path/to/folder 
Create an empty file without opening an editor.
	>mkdir file_name
Copy a file into another directory, and copy an entire directory.
	>cp file_name directory_name/
	>cp file_name directory_name  
Move a file, and rename a file in the same step.
	>mv original.txt path/to/folder/new_name.txt
Remove a file and remove a directory with its contents.
	>rm file_name.txt
	>rm -r directory_name
Display the contents of a text file, and display two files one after another.
	>cat file1.txt
	>cat file1.txt file2.txt
Write a line of text into a file without opening an editor, and add another line without removing the first
	>echo "line without opening an editor on first line" > my_file.txt
	>echo "line without opening an editor on last line" >> my_file.txt


## Task 2.1 – Research
Print the absolute path of your home directory, and explain what ~ expands to.
"pwd". "~" is the sortent version of the absolute path to current user home directory

Tell an absolute path from a relative path.
absolute path: /Users/kamillus/file/
Relative path: /../../ to move up paths pr /file_name

Create several sibling directories in one command using braces.
mkdir -p parent/{1,2,3,4}

Create a nested directory tree when the parent directories do not exist yet.
mkdir -p parent/child

Return to the previous directory you visited, not the parent.
pushd <file_we_want_to_visit>
popd

Copy a directory so that its contents appear inside the destination.
cp -r /path/to/file/* path/to/desitination/

Move a directory into another directory and rename it in the same command.
mv path/to/directory path/to/another/directory/rename_directory

Write text into a file, replace its contents, and append to it without replacing them.
echo "text into a file" > file.txt
cat "replace its contents" file.txt
echo "append" >> file.txt

Finish input when a command is reading text from the keyboard.
cmd+d

List a directory tree recursively and find files by name.
tree 
find. -name "filename.txt"

## Task 3.1 – Research
What a public-key pair is, and which half is sent to GitHub.
A key pair consisting of a private key and a public key, and you sent the public key to GitHub

What ssh-keygen -t ed25519 -C "comment" creates, and what the comment is used for.
It creates a new ed25519 ssh cryptographic key pair. The comment makes it readable by humans

Where SSH keys are stored by default.
in the ".SSH" folder

What the difference is between id_ed25519 and id_ed25519.pub 
The first one is your private key and should stay secret whilst the second is the public one used to share with github

What a passphrase protects, and how it differs from your GitHub password.
It a secret sequence of words and character used as an encription key whilst the GitHub password is used to log into your account and authenticate your ID

What ssh-agent and ssh-add do, and when they are useful.
The SSH-agent holds you decripted private key in memory, whilst SSH-add is used to add those keys into the agent. Allows you to not have to re-type your key pharse everytime you connect with a server or reposetory

Which permissions the .ssh directory and the private key need.
SSH needs 700 octal model and "drwx------" and the private key needs a 600 octal model and "-rw-------"

Where in the GitHub settings a new SSH key is added, and what the title field is for.
Under settings, SSH and GPG key and then click new SSH key, title field allows you to know under which device the key is from

How to test the connection with ssh -T git@github.com , and what a successful answer looks like.
enter the comand ssh -T git@github.com and this message should apper
Hi kamillus08! You've successfully authenticated, but GitHub does not provide shell access.

Which form of the repository URL uses SSH instead of HTTPS
Repositories that start with SSH:// or git@://


––––––––––––––
QUESTIONS TO INVESTIGATE:
Which of the two files is safe to publish, and why?
The one denoted .pub, becasue the other one hackers can use to attack your computer
What does a fingerprint identify, and why is it shorter than the key?
It acts as a way of identifying your public key to you, whilst it is kept short to allow us humans to read it with a lower probability of error compared to the long public key.
Why did GitHub reject the practice key in step 6?
As it isnt linked to your github acount, and since IdentitiesOnly=yes it only looks for the newly created key which it cant find and doesn't match the one given in github
What did the -C option change in the generated files?
it adds plain text comments to the very end of the .pub key, 
What does the passphrase protect if the private key file is copied?
It protects the rest of your device from cyber attacks through encrypting the rest of your disk.
What can you do if you lose the private key but the public key is still on GitHub?
You must create a new private and public key deleter the old one and then upload the new public key to git hub
Why does SSH refuse to use a private key with permissions that are too open?
Because other accounts could steal your data if it doesn't match the given security protocols.




## Task 4.1 – Research
What git init creates, what it prints, and where the history is stored.
creates: A hidden .git subdirectory inside your currect project folder with internal subdirectories and configuration files
prints: Initialized empty Git repository in /path/to/your/project/.git/ 
Stored: everything will be inside the hidden .git folder 

Which branch name git init chooses on your system, and how to rename it to main.
Historicaly it was master yet in recent "instalations" it is named main. Rename it through "Git branch -M main"

How to set user.name and user.email , where Git stores them, and what --local changes.
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
stores them for --global in your user home directory at ~/.gitconfig

What the working tree, the staging area, and the repository are.
The files and folders that you are currently checked out on your disk.
The staging area is binary file acting as a draft zone where you prepear and organize the exact changes that will go into your next commit.
Repositories are a permanent data base where git stores all committed snapshots, commit metadata, and branch history

What git status reports for an untracked file, a modified file, and a staged file.
Untracked: Are listed under Untracked files (in red), git sees the file in your working tree, but not in the staging area or past commit.
Modified: Listed under Changes not staged for commit (in red) as modified: they have changed in your working tree but the edits haven't been staged yet. 
Staged: listed under Changes to be commited (in green) as "new file:" these changes are ready for the next commit.

What the difference is between git diff and git diff --staged.
git diff: Compares your working tree against your staged area (showing changes made since the last git add)
git diff --staged: Compares the staging area with your last commit  (exactly what will be recorded if you commit right now)

What git add file stages compared with git add . .
git add file: stages changes only for a specific file 
git add .: stages all changes for the entier working direcotry and subdirectories

What a commit records besides the changed files.
Author name and email(original ceator) and timestamp
Committer name and email (person who commited) and time
Commit message (what changed)
Parent commit hash (creates a history graph)
Root tree hash (directory structure snapshot)
Unique SHA-1 (or SHA-256) hash calculated from all of the above.

How to read git log --oneline , git show HEAD , and git log --stat .
git log --oneline: displays one commit per line, showing only the abbreviated commit hash, branch/tag pointers (like HEAD -> main), and the first line of the commit message.
git show HEAD: Displays the full metadata (author, date, message) and the complete line-by-line code diff of your most recent commit (HEAD).
git log --stat: Lists the standard commit history along with a summary of which files were changed in each commit, how many lines were added (+) or removed (-), and a visual bar chart of the changes.

What .gitignore does, and what it cannot do to a file that is already tracked.
Tells git to ignore matching untrakced files so they dont clutter git statues and arent accidentlly staged by git add. .
It cannot stop tracking a file that is already committed or staged. Once a file is in Git's index, changes to it will still be tracked even if you later add its name to .gitignore. To fix that, you must untrack it first with git rm --cached <file>.

————————
Questions to investigate
Did git init create a commit? What does git log show immediately after it?
No it didnt create a commit, it fails with a fatal error

What is inside .git , and what would remain on disk if you deleted it?
Internal database containing HEAD, config, objects/, ref/, and index. Deleting .git would only leave your current working directory deleting all commit history and version control tracking

Why did Git show two paths after a plain mv but one rename after git add -A ?
Git sees a missing tracked file and a brand new untracked file (idea.md). Therefore git add -A will stage both the deletions and the addition into the index.
Furthermore gits rename detection matches the identical blob hashes dysplaying them as a single rename.

What is the difference between the output of git diff and git diff --staged ?
git diff compares your working directory against the staging area.
git diff --staged compares the staging area with the last commit

What does HEAD point to after the fourth commit?
HEAD points symbolicaly to your active branch ref, in turn pointing to the SHA-1 commit hash of the fourth commit.

What does git status say about a deleted tracked file before and after staging?
Before: "deleting: filename.md" in red under changes not commited
After:  "deleting: filename.md" in green under changes to be commited

What does git add . include that git add notes.md does not?
git add . stages all commits across the entire working directory with all subdirectories
git add notes.md only stages the commits for notes.md

