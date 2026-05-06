# Markdown Editor

### About

Markdown is a special plain text formatting language that is extremely popular among developers. It is used in
documents, research articles, GitHub README files, and other things. In this project, you will write an editor that
will be able to recognize several tags,structures, and save your results to a file. You will practice concepts
frequently tested in technical interviews at top tech companies.

### Stage 1: [Meet the Markdown!](https://hyperskill.org/projects/162/stages/839/implement)

_Learn the basic syntax of the Markdown language and try to determine the source code of the snippet._

Using the print() function, output the source (raw) code a given snippet of Markdown.

![image](https://ucarecdn.com/7304cc76-509f-4a44-a910-3ed01335aa2e/-/crop/343x295/997,319/-/preview/)

### Stage 2: [How do I use it?](https://hyperskill.org/projects/162/stages/840/implement)

_Think about the functionality and code a piece to help users understand how the tool works._

##### Description

Before we start implementing the project, we need to think about the functionality. Let's review the basic features:
- plain - a normal text without any formatting;
- bold/italic - self-explanatory;
- inline-code - i.e. `python editor.py`
- link - i.e. [google.com](https://www.google.com)
- header - look at the header of this page
- unordered list - this very list is an example of an unordered list
- ordered list - a list with enumerated items
- new-line - switches to the next line

Along with the features above, let's also add two special commands:
- !help - prints available syntax commands
- !done - saves the markdown and exits the program

##### Objectives
Implement the help function (`!help`) that will print the available syntax commands, which we listed above, as well 
as the special commands.

Implement the exit function (`!done`) that exits the editor without saving.

Ask the user for input:
- Prompt `Choose a formatter:`
- If the input contains one of the correct formatters (plain, bold, italic, etc.), ask for the input once again.
- If the input contains no formatters or an unknown command is sent, print `Unknown formatting type or command` and 
  ask for input again.
- If the input contains `!help`, print the list of available commands.
- If the input contains `!done`, exit the editor without saving.

### Stage 3: [Text formatting](https://hyperskill.org/projects/162/stages/841/implement)

_Write the code to implement basic Markdown in-line tags._

###### Description

Now we will try to implement the formatters that we have discussed before. We won't include ordered and unordered lists,
for now. This also means that we will not display them in the help command. We'll implement them in the next stage.

###### Objectives

The program should work in the following way:
1. Ask the user to input a formatter.
2. If the formatter doesn't exist, print the following error message: `Unknown formatting type or command`.
3. Ask the user to input text that will be applied to the formatter: `Text: <user input>`
4. Save the text with the chosen formatter applied to it and print the Markdown. Each time, you should print out the 
   whole text in Markdown accumulated so far.
5. The formatters will require different inputs as follows:
   - **Headings** require a **level** and a **text**. The level is a number from 1 to 6. If the input is out of bounds, print the 
     following error message: `The level should be within the range of 1 to 6` and ask the user for input again. A 
     heading should always be printed on a new line and automatically add a new line at the end.
   - **Plain**, **bold**, **italic**, and **inline-code** formatters require only text input. They should **not** add an
     extra space or line break at the end and should add any new formatted text to the end of the previous text.
   - The **new-line** formatter does not require any input.
   - **Link** requires a **label** and a **URL**. This formatter should not add an extra space or line break at the end.
    

### Stage 4: [Ordered and unordered lists](https://hyperskill.org/projects/162/stages/842/implement)

_The lists are great! Let's figure out how to use them in our markdown tool._

###### Description

Remember the ordered-list and unordered-list formatters that we skipped in the previous stage? Let's get back to them.
Markdown lists are straightforward; there are two types: ordered and unordered. An ordered list itemizes the elements
(1., 2., 3., etc.) while an unordered list does not.

###### Objectives

Time to implement the `ordered-list` and `unordered-list` formatters. It can be done in two separate functions, but it
can also be done in one. We'll leave it up to you.

However you decide to implement them, both of them should work as follows:
```
Number of rows: > 3
Row #1: > First item
Row #2: > Second item
Row #3: > Third item
```
The number of rows should be greater than zero. If it is not, print the error message `The number of rows should be 
greater than zero` and ask the user for input again. Both list types should add a new line at the end of the text.

### Stage 5: [Save the results](https://hyperskill.org/projects/162/stages/843/implement)

_Learn how to save your results to a file._

###### Description

Now that our program can recognize some formatters and special commands, as well as print the results, we need to
add an invaluable feature: saving the results to a file.

###### Objectives

Modify the `!done` function so that apart from exiting the program, it will save the final result of the session to a 
file. The file should be named `output.md` and be saved in the current directory. If the file already exists, overwrite 
it.