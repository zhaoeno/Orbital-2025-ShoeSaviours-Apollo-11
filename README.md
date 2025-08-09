# shoeSaviours!
Orbital 2025 :) 
Our project aims to create a platform for people to be able to source for second-hand shoes easily according to their taste and preferences, revamp and restyle their current shoes and communicate with other shoe lovers. 

Level of achievement: Apollo 11

## Table of contents
- Relevant Links 
- Formulation of project idea
- Features of the system
- System design
- Development plan
- How to others can deploy and test our web app  

### Relevant Links
- [ReadMe (Google Doc)](https://docs.google.com/document/d/1BX6SxtEuGy-gq01vRL0Di_94j5qeb0pBzSLW3ZiFl04/edit?usp=sharing)
- [Project Log](https://docs.google.com/spreadsheets/d/1SylCj2RqDog2czfmgzP_iPLygGsm1DOwqJDhblFyAVE/edit?usp=sharing)
- [Project Video](https://drive.google.com/file/d/1XRTTyHPVwbyXAJuK0g9byKkR4xMzkEL7/view?usp=drive_link)
- [Project Poster](https://drive.google.com/file/d/16Zx2De60LdRbI42UQH9WYELbGGloeBb4/view?usp=drive_link)




### Formulation of project idea
#### Motivation 
In Singapore, there are many thrift stores selling second-hand clothing and bags. However, we noticed that there is a lack of attention on second-hand shoes. As huge fans of shoes with an unwavering determination to contribute to sustainability efforts, our team decided to come up with an web app that encourages people to not throw away their shoes, but rather, utilise the features in the web app to sell their pre-loved shoes to others, spice up their shoes and connect with like-minded sustainability shoe lovers. 

#### Aim 
Our project aims to create a platform for people to be able to source for second-hand shoes easily according to their taste and preferences, revamp and restyle their current shoes and communicate with other shoe lovers. 

#### Target Audience
Our target audience are people who are:
- looking for an CONVENIENT place to buy/sell their shoes
- looking to REVAMP their shoes 
- keen to be INVOLVED in sustainability efforts
- Interested in CONNECTING with like-minded shoe-lover and environmental lovers



### Features of the System
Our web app is an all-in-one platform for all services for sustainable shoe fashion community-building. Below are the key features:

#### Second-Hand Shoe Listings
We have created an interface for users to view and sell second-hand shoes. To list their shoes, sellers can specify shoe details such as: shoe name, brand, price, size, size system, condition of shoe, shoe types, intended for and shoe image. Sellers can also include an image of their shoes and upload brief descriptions for the listing. 

#### Search and Recommendation System
Our search and recommendation system was built for users to get updated recommendations based on their preference indicated by the options they chose when filtering for shoes. This is done via a machine learning model which would recommend users shoes based on their behaviour and preferences.

#### Shoe Makeover Service
Through the vendors listed in our shoe makeover service page, users can send their worn-out or second-hand shoes for cleaning and design by booking an appointment with them through our web app. For vendors who wish to join our program, we have also included an option for them to directly contact us. 
  
#### Sync of Googgle Calendar for booking of shoe makeover services
In our web app, users are able to book an appointment with the vendors through selecting the date and time. These details are stored into our backend system and their booked dates and times are reflected in their account. To better aid in the booking process, we synced this data to Google Calendar, which users would most likely use more often in real life. From there, they can set their notification reminders accordingly. 

#### Buyer-Seller Chat System
We created an in-built chat system for buyers and sellers to interact with one another. This chat would allow buyers to ask seller questions about listings and discuss delivery options or payment methods for their listing of interest. 

#### Community Forum
We are creating a community forum where users can share photos, tips, and stories related to shoe sustainability. In this forum, users will also be able to engage in discussions or ask questions.
  
#### Content Moderation System
We are building a content moderation system which will scan forum posts and chat messages to check for inappropriate language. Inappropriate content will be flagged and automatically removed from viewing


### System Design 
#### Frontend
- HTML & CSS: Defines structure and style of web pages 
- Javascript (JS): Adds interactivity and dynamic behaviour (Eg: Chat & Booking)
- Bootstrap: HTML, CSS and JS library to make responsive UI and UX components
- Jinja2: Flask’s templating engine used to generate dynamic html on the server using Python logic and syntax ({% for service in design_services %}, {{% extends layout.html %}})


#### Backend:
- Python: Core programming language for logic and ML
- Flask: Web framework to handle routing, page rendering and REST APIs
- Flask-Login: Handles user authentication
- Flask-Session: Store user session data securely
- Flask-Migrate: Manages database schema migration/changes with Alembic
- Werkzeug: Security and hashing 


#### Database
- SQLite: Lightweight relational database
- SQLAlchemy: Object Relational Mapper (ORM) for interaction with SQLite database via python classes rather than raw SQLqueries
- Alembic: Used via Flask-Migrate to handle database migrations when models change 

#### Machine Learning
- scikit-learn: Library with commonly used ML algorithms (Eg: Nearest Neighbours)
- NumPy: Used for vector operations for ML


#### Testing
- Pytest: Simple testing framework for Python to conduct unit and integration testing


### Development Plan
#### Project objective (DONE)
Refer to section on “Formulation of project idea”


#### Outline of Tech stack (DONE)
Refer to section on “System Design”

#### Development plan: (DONE)
**Stage 1:** [Milestone 1]
- Login, Sign-up
- Error handling 
- Integrated frontend + backend 

**Stage 2:** [Milestone 2]
- Shoe makeover service interface
- Second-hand shoe listing interface 

**Stage 3:** [Milestone 2]
- Buyer-seller chat system
- Machine Learning with filter system
- Sync to Google Calendar 

**Stage 4:** [Milestone 3]
- Content Moderation System

**Stage 5:** [Milestone 3]
- Community Forum

 **Stage 6:** [Milestone 3]
Check through our web app :) 

### How others can deploy and test our web app 

#### First Time Use

1. Create a virtual environment
python -m venv venv

2. Activate Virtual environment
.\venv\Scripts\Activate.ps1

3. Install dependencies
pip install -r requirements.txt

4. Enter project directory
cd project

5. flask run


#### Subsequent Uses
1. Activate Virtual environment .\venv\Scripts\Activate.ps1

2. Enter project directory
cd project

3. flask run

