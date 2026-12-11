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

This project is a bassic forum board. With administrative functions, light and dark mode, different users, persistent post history using a sqlite3 database, 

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

[Add refined functional and non-functional requirements and user stories.]

# Design and System Architecture

## System Flow

- User logs in.
- User selects which board they want to message on or creates a new board.
- User can send a message in that board or start a thread.
- User can message within that thread.
- Messages should automatically update.
- A user should be able to delete their own comment.
- An administrator should be able to delete any comment.

## Flowchart

[Insert system flowchart here.]

## Decomposition Diagram

[Insert decomposition diagram here.]

# Implementation

[Add screenshots, explanations and relevant code examples demonstrating the implementation of the main features.]

# Testing

[Add the testing plan, test cases, results, errors encountered and fixes.]

# Agile Development and Task Planning

## Task List

### Persistent Messaging
- Decide on a database format.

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