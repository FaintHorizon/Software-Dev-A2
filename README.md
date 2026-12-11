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

[Insert system flowchart here.]

## Decomposition Diagram

[Insert decomposition diagram here.]

# Implementation

[Add screenshots, explanations and relevant code examples demonstrating the implementation of the main features.]

# Testing

| **Test No:** 	|               **What Was Tested**               	|                          **What Was Expected Outcome**                         	|                                                          **What was actual Outcome**                                                         	| **Any Changes Required** 	|
|:------------:	|:-----------------------------------------------:	|:------------------------------------------------------------------------------:	|:--------------------------------------------------------------------------------------------------------------------------------------------:	|:------------------------:	|
|     **1**    	| Log in using valid Credentials                  	| The user should be succesfully loged in                                        	| The user succesfully logged in                                                                                                               	|           None           	|
|     **2**    	| Attempt to log in with invalid Credentials      	| The user should not be able to log in                                          	| The user was unable to log in                                                                                                                	|           None           	|
|     **3**    	| Attempt to bypass login by changing the address 	| Flask should reject and boot back to main                                      	| Flask rejects the attempt and redirects to main                                                                                              	|           None           	|
|     **4**    	| Create a new Forum                              	| The User should be able to Create a new Forum                                  	| The user can Create a new Forum                                                                                                              	|           None           	|
|     **5**    	| Create messeges within a forum                  	| The user should be able to Post messeges within a forum                        	| The user can Post messeges within a forum                                                                                                    	|           None           	|
|     **6**    	| Create a thread within a message                	| The user should be able to Create a thread within a message                    	| The user can Create a thread within a message                                                                                                	|           None           	|
|     **7**    	| Users deleteing their own content               	| The user should be able to delete their own content                            	| The user can Delete their own content                                                                                                        	|           None           	|
|     **8**    	| Users deleting other content                    	| The user should not be able to delete other peoples content                    	| The user cannot Delete other content due to the button being removed if its not there own                                                    	|           None           	|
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

[Insert a link or screenshots of the project task board here.]

## Development Process

[Explain how tasks were planned, organised, implemented and tracked.]

# System Evaluation

[Evaluate how well the finished application meets the original requirements. Include strengths and limitations.]

# Reflection

[Discuss individual contributions, development challenges, decisions made, project management and skills gained.]

# Technologies, Tools and Methods

[Compare the technologies, tools and development methods considered. Explain why the selected options were used.]

# Installation and Deployment

[Add installation instructions, dependencies, repository link and deployment link.]

# References and Credits

[Add references for external resources, libraries, tutorials and any third-party code used. Use Harvard referencing where appropriate.]