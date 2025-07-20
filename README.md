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
- [Project Video](https://drive.google.com/file/d/1ZV9VJAixYbcr0Qc2kysAYtthirRWyF6Z/view?usp=drive_link)
- [Project Poster](https://docs.google.com/presentation/d/1D0z-ApeZXJTDRRIr16X_yP2dJLbYUt4PwVGe8Ave6bU/edit?usp=sharing)




### Formulation of project idea
#### Motivation 
In Singapore, there are many thrift stores selling second-hand clothing and bags. However, we noticed that there is a lack of attention on second-hand shoes. As huge fans of shoes with an unwavering determination to contribute to sustainability efforts, our team decided to come up with an web app that encourages people to not throw away their shoes, but rather, utilise the features in the web app to sell their pre-loved shoes to others, spice up their shoes and connect with like-minded sustainability shoe lovers. 

#### Aim 
Our project aims to create a platform for people to be able to source for second-hand shoes easily according to their taste and preferences, revamp and restyle their current shoes and communicate with other shoe lovers. 

#### Target Audience
- People who are looking for an CONVENIENT place to buy/sell their shoes
- People looking to REVAMP their shoes (through eg shoe makeovers)
- People keen to be INVOLVED in sustainability efforts
- People who wish to CONNECT with like-minded shoe-lover and environmental lovers



### Features of the System
Our web app is an all-in-one platform for all services for sustainable shoe fashion community-building. Below are the key features:

#### Shoe Makeover Service
- Users can send their worn-out or second-hand shoes for:
   - Cleaning
   - Refurbishing (e.g. sole repairs, leather care)
   - Customisation (e.g. repainting, charm addition)
- Users can search for makeover services or individual shoe service providers
- Users can book slots for shoe makeover services 

#### Second-Hand Shoe Listings
Simple interface for users to sell second-hand shoes
- Sellers can specify shoe details such as:
  - Size, style, colour and brand
- Listing include image uploads and brief descriptions

#### Search and Recommendation System
System for users to search for second-hand shoes and get updated recommendations for their shoes
- Users can search for shoes using filters based on:
  - Size, style, colour and brand
- A basic machine learning model may recommend shoes based on user behaviour and preferences.

#### Buyer-Seller Chat System
In-built chat system for buyers and sellers to interact
- Chat allows buyers and sellers to:
  - Ask questions about listings
  - Discuss delivery options or payment methods

#### 5 Star-Rating System
- Buyers and sellers can rate each other after transactions.
- Ratings are based on communication, delivery time, and product satisfaction.
- Ratings help build credibility and trust in the community.

#### Content Moderation System
- Forum posts and chat messages are scanned for inappropriate language.
- Inappropriate content is flagged and automatically removed
- Repeat offenders will be blocked from using platform

#### Community Forum
- Users can
  - Share photos, tips, and stories related to shoe sustainability.
  - Engage in discussions or ask questions.


### System Design 
#### Frontend
- **React**: Builds a responsive and interactive user interface using JavaScript
- **HTML & CSS**: Used alongside React for page structure and styling
- **Jinja2**: Flask’s templating engine for server-side rendering of HTML (e.g., using `{% extends %}` and `{{ variable }}`)

#### Backend:
- **Flask** (Python): Handles API routing, business logic, and communication with the database

#### Database
- **SQLite3**: Lightweight, file-based relational database system for storing user data, listings, and transactions

#### Utilities
- **Werkzeug**: Provides secure password hashing for user authentication
- **Flask-Session**: Maintains user login sessions securely

#### Machine Learning
- **scikit-learn**: Powers the recommendation system 


### Development Plan
#### Project objective (DONE)
Refer to section on “Formulation of project idea”


#### Outline of Tech stack (DONE)
Refer to section on “System Design”

#### Development plan:
**Stage 1:** [Milestone 1]
- Login, Sign-up
- Error handling 
- Integrated frontend + backend 

**Stage 2:** [Milestone 2]
- Shoe makeover service interface
- Second-hand shoe listing interface 

**Stage 3:** [Milestone 2]
- Buyer-seller chat system
- 5 Star-Rating system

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

