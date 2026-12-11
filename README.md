# Software Development A2 – Forum Board

## Running the Program

Running this program requires a Fernet key. A demonstration key is supplied separately in the accompanying Word document.

This key is used to encrypt and decrypt user passwords. Without the correct key, existing user passwords will not work. If the key is lost, user accounts will need to be regenerated using a new key.

When the program starts, it will ask you to enter your key in the terminal if it cannot find one.

I recommend creating a JSON file in the root directory called `FernetKey.json` and adding it to `.gitignore` so that the key is not uploaded to the public repository.

The file should contain:

```json
{
    "FernetKey": "Your Fernet Key"
}
```

If the program finds this file, it will automatically use the stored key. It can detect whether the key is broken, but it cannot determine whether a valid key is the correct one.

A new key can be generated using `UserCreator.py`. However, generating a new key means that the user accounts must also be recreated using that key.

All user accounts must use the same Fernet key. Otherwise, the key would need to be changed each time the program is started to access accounts created with different keys.

## Table of Contents

1. [Introduction and Project Overview](#introduction-and-project-overview)
2. [User Profiles](#user-profiles)
    - [Profile One – Sasha Trowel](#profile-one--sasha-trowel)
    - [Profile Two – Bob Trevet](#profile-two--bob-trevet)
3. [Requirements and Initial Specification](#requirements-and-initial-specification)
    - [High-Level Functions](#high-level-functions)
    - [Initial Specification](#initial-specification)
4. [Design and System Architecture](#design-and-system-architecture)
    - [System Flow](#system-flow)
    - [Decomposition Diagram](#decomposition-diagram)
5. [Implementation](#implementation)
6. [Testing](#testing)
7. [Agile Development and Task Planning](#agile-development-and-task-planning)
8. [System Evaluation](#system-evaluation)
9. [Reflection](#reflection)
10. [Technologies, Tools and Methods](#technologies-tools-and-methods)
11. [Installation and Deployment](#installation-and-deployment)
12. [References and Credits](#references-and-credits)

---

# Introduction and Project Overview

This project is a basic forum board. With administrative functions, light and dark mode, multiple users and persistent post history using an SQLite3 database.

As a forum board so over direct messaging its more of a community, multiple users all contributing their own slice of life and perspective. The different sections breaking down into forums, messages and threads allow topics to flow more easily and avoid getting sidetracked.

Treat a forum as the overarching category, say automotive. Then in messages you can have your individual discussions. One may be about a new law being introduced, another about the latest releases from a certain manufacturer etc. Then you have threads, this is more where the actual discussion is meant to happen. Say we have a message in automotive about record breakers, the thread will be the actual discussion, talking about the Veyron hitting 300 as the first production car, the back and forth between Rimac and Koenigsegg of breaking each other's records every other month etc.

This is possible as anyone can create any forum or message, so they are not limited to discussions that already exist and were made by the admins. This allows the community to develop its own topics rather than relying on administrators to create everything beforehand.

Further functionality may include things like image embedding, but for now this can be done by just using a link to a site like YouTube for video or Imgur for images.

# User Profiles

## Profile One – Sasha Trowel

**Age:** 32

**Background:** Sasha likes spending her evenings messaging her friends. As such, a messaging application needs to retain data between sessions and be quick to update. Colour options would also be useful, allowing at least two different themes.

## Profile Two – Bob Trevet

**Age:** 26

**Background:** Bob has a large family that is very spread out. For arranging events and having conversations, persistent messaging and threads for when a conversation branches off would be useful.

# Requirements and Initial Specification

## High-Level Functions

- Persistent messaging
- Colour themes
- Threads

## Initial Specification

The rough overview of this project is a messaging board allowing users to create forums, manage them and reply within the forum.

The users would like data to be retained between sessions, quick updates, internal threads and different colour schemes.

### Functional requirements

- Users log in with account credentials
- Users must create new forums
- Users must create messeges within forums
- Users must create threaded replys within messeges
- Users must be able to delte their own messeges, threads and forums
- Admins must be able to delete content created by other users or admins
- Admins must be able to manage and delete user accounts
- Users must be able to switch between light and dark themes
- Forums, Messeges and Threads must persist between sessions

### Non-Functional requirments

- The application should have a simple understandable interface
- The application should have both light and dark themes
- User data and forum content should be retained when application is restarted
- Access to admin panel is restricted to only admins
- The applications should support multiple users accessing shared forum content
- Messeges and threads should have a maximum character limit of 2000 characters

## User stories

### Sasha

- As a User i want messeges to be saved so that I can return to a previous conversation
- As a User I want to be able to switch between light and dark themes to use what is the most comfterble

### Bob

- As a user I want to be able to create threads so conversations can branch without disrupting the flow
- As a user I want to be able to create forums  so new topics can easily be discused

### Admin

- As an admin I want to easily be able to manage the content and the users

# Design and System Architecture

## System Flow

- User logs in.
- User selects which Forum they want to message on or creates a new Forum.
- User can send a message in that forum or start a thread.
- User can message within that thread.
- Messages should automatically update.
- A user should be able to delete their own content.
- An administrator should be able to delete any content.

## Flowchart

<img src=".\Imgs\SDA2 Flowchart.png" alt="Flowchart"><br>

## Decomposition Diagram

<img src=".\Imgs\SDA2 Decomp.png" alt="Decomp"><br>

# Implementation

### Light vs Dark mode
For the light mode I went for light blue and white compared to dark with blacks and reds
<img src=".\Imgs\Light Mode vs Dark Mode.png" alt="Light and dark mode exhibition"><br><br>

### Login and Authentication
The login authentication is controlled by this section of code it decrypts the stored password for the requested account and compares it agaisnt the user submited if it mathes it will move you onto the main page

<img src=".\Imgs\Login Auth.png" alt="Login Authentication"><br><br>

### Admin Dashboard
The admin panel is controlled by this mainly it makes sure that A) the user accessing it is an admin and B) that they dont delete another admin accounts
The lower half of the code goes through removing their threads, messeges and finaly from the authuser.json file

<img src=".\Imgs\Admin Panel.png" alt="Admin Panel"><br><br>

### User Deletion controls

If you are not an admin you can only delete your own messegs that is controlled by the code arround line 361-364 which checks if either A) you own it or B) you are an admin displaying the delete button if you are one, the other or both

<img src=".\Imgs\Forum Board.png" alt="Forum Board"><br><br>

# Testing

| **Test No:** 	|               **What Was Tested**               	|                          **What Was Expected Outcome**                         	|                                                          **What was actual Outcome**                                                         	| **Any Changes Required** 	|
|:------------:	|:-----------------------------------------------:	|:------------------------------------------------------------------------------:	|:--------------------------------------------------------------------------------------------------------------------------------------------:	|:------------------------:	|
|     **1**    	| Log in using valid Credentials                  	| The user should be succesfully loged in                                        	| The user succesfully logged in                                                                                                               	|           None           	|
|     **2**    	| Attempt to log in with invalid Credentials      	| The user should not be able to log in                                          	| The user was unable to log in                                                                                                                	|           None           	|
|     **3**    	| Attempt to bypass login by changing the address 	| Flask should reject and boot back to login                                      	| Flask rejects the attempt and redirects to login                                                                                              	|           None           	|
|     **4**    	| Create a new Forum                              	| The User should be able to Create a new Forum                                  	| The user can Create a new Forum                                                                                                              	|           None           	|
|     **5**    	| Create messeges within a forum                  	| The user should be able to Post messeges within a forum                        	| The user can Post messeges within a forum                                                                                                    	|           None           	|
|     **6**    	| Create a thread within a message                	| The user should be able to Create a thread within a message                    	| The user can Create a thread within a message                                                                                                	|           None           	|
|     **7**    	| Users deleteing their own content               	| The user should be able to delete their own content                            	| The user can Delete their own content                                                                                                        	|           None           	|
|     **8**    	| Users deleting other content                    	| The user should not be able to delete other peoples content                    	| The user cannot Delete other content due to the button being removed if its not their own plus server side checks to make sure its a valid request                                                    	|           None           	|
|     **9**    	| Admins able to delete any content               	| The admin should be able to delete any content                                 	| The admin can delete any content                                                                                                             	|           None           	|
|    **10**    	| Only admins can access the admin panel          	| The button is only visable to admins and redirects if not an admin             	| The page redirects you if not an admin and button is not visable                                                                             	|           None           	|
|    **11**    	| Ability to delete a user in admin pannel        	| The admin should be able to delete a user, removing their threads and messeges 	| The admins can delete a user and their post history leaving forums for manual deletion                                                       	|           None           	|
|    **12**    	| Switch between light and dark theme             	| Clicking the button switches the theme between light and dark                  	| The button succesfully switches between light and dark                                                                                       	|           None           	|
|    **13**    	| Entering a search term into forum search        	| It should show matching resualts or no resualts if not match                   	| It shows matching resualts or no resualts if not match                                                                                       	|           None           	|
|    **14**    	| Unable to post more then 2000 characters        	| You should not be able to enter a messege of over 2000 characters              	| You cannot enter a messege even using consol and scripts to enter a larger amount into the text box serverside validation blocks the attempt 	|           None           	|
|    **15**    	| Restarting the application messeges persist     	| The database should not be remade every restart                                	| All data persits between restarts                                                                                                            	|           None           	|

# Agile Development and Task Planning

## Task List

### Persistent Messaging
- SQLite3 For the database managment

### User Interface
- Use Flask.
- Include at least a light and dark theme.
- Avoid relying on simple black and white colour schemes; check the contrast of the chosen colours.

### Threads
- Allow users to reply within a messaging board and start a side conversation.

## Kanban Board

<img src=".\Imgs\Kanban Board.png" alt="Kanban Board"><br><br>

## Development Process

The project was developed using an agile methodology, working through feature by feature over having everything ready in one go. This allowed each feature to be devolped and tested before moving onto the next one.

This was aided by the use of a kanban board allowing the easy organisation of items into stages, such as backlog, in progress, completed, and review. I refered back to this board throughout the project to keep an eye on my progress and what needed to be done next.

# System Evaluation

Overall I would say this project worked out well, I met all the system requirements thought there are a couple of pain points. 

The first is no real time update is a little annoying causing users to have to refresh or switch to a different version then back. This could be fixed by using a fetch command in javascript for periodic polling, or websockets to notify the user when to refresh if the database gets updated.

The second is just upon looking at it for long enough the naming of the catagories could be imporved this is a relativly simple fix just jumping through the pages and code switching out a messeges to post here and there. This would make the naming scheme more conventional as it would be Forum, Post, Thread over forum, messeges, thread. As the messeges do act alot more like a post then a continued chat

As this is only a prototype its not fully deployed anywhere and runs entierly localy, which works fine for prototyping but would maybe require some tunning to get working in a deployed enviroment.

This also means that for a relativly static setup the security method is fine, but for full deployment realisticaly the password encryption should be changed to use something like Argon2ID (PyCryptography, 2014) over Fernet so keys arnt needing to be juggled as much and the flask session key would need some more protection.

Finaly for full deployment there should be a way for users to create and validate their own accounts, and admins to promote users to admmin.
Currently the only way to create an account is to run the accountcreation program which will update the json with relative details and encrypted passwords.

A few extra bits would be nice having things like image or video support, filtering on the forums maybe tags you can add when creating them. An implementation of account recovery so if a user forgets a password its possible to reset it without just manually editing the JSON.

# Reflection

The project has been a good learning experience. Working on a larger application than previous work meant I had to consider more carefully how the different parts fitted together.

One of the main learning points was working with SQLite and Flask. While I have previous experience in Python, these were new frameworks and technologies for me. Learning things like how information is passed between Python and HTML using Jinja, how to write to a database from Python, and how to set it up so it doesn't wipe the database every time it is used.

A challenge was keeping the different parts working together. Due to the incremental development, this was easier, as you generally knew where to look when something broke, and it allowed for easier testing during development. However, in hindsight, spending more time planning the project, researching how best to organise the database and considering how the different modules would interact could have made the road to the end a little smoother.

Using tools like a Kanban board allowed me to keep the work in a somewhat organised fashion and helped stop less obvious tasks from falling to the side.

If I were to do a project like this again, the main area I would want to improve is security. Replacing the current Fernet-based password encryption with a proper password-hashing method would be one of the biggest improvements. Overall, though, I am happy with how this project worked out and believe I have met the requirements set out in the brief.

# Technologies, Tools and Methods

### List of tools Used

- Python
- HTML
- CSS
- Javascript
- Bootstrap 5
- Jinja
- Python Libarys and Moduels
    - Flask
    - SQLite3
    - Cyrptography
    - Secrets
    - JSON

### Development Tools

- Visual Studio Code
- Github and GIT
- Browser Development Tools
- Affinity Designer 

### Methods

- Agile Development
- Kanban
- Relational Database Design
- Client Side and Server Side validation
- Iterative Devlopment

# Installation and Deployment

### Requirements
- Python
- Python Libaries
    - Flask
    - SQLite3
    - Cyrptography
    - Secrets
    - JSON
- A clone of the repository
- (Optional) Prexisting User credentials and Fernet Key (Availble in the submited project evaluation document)

### Instalation

1. Clone the Repository from github
2. Install the stated python libarys
3. Use the Usercreator script in terminal to generate a new fernet key and your first user
4. Configuer Fernetkey.json as shown at the top of readme making sure is on the gitignore list
5. Check the user creator worked by looking in authuser.json
6. Run main.py and go to the local address shown in terminal

# References and Credits

PyCryptography (2014). Fernet (symmetric encryption) — Cryptography 2.9.DEV1 documentation. Cryptography.io. Available at: https://cryptography.io/en/latest/fernet/ [Accessed 11 Dec. 2026].