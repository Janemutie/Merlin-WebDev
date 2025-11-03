## MODERN WEB DEVELOPMENT
Front End : client side of the web app : what your user can see and interact
Back End :server scripting of the web app : database infrastructure, serverr scripts
Middleware service : API'S application programming interface : system that allows two or more softwares to communicate with each other
### DAta flow
1. static data : data resides within the project structure of web application
2. Dynamic data 1.dataase within the connected server / 2. other servers that are not part of the web app

Front End(Request for data)  ->  directly (framewors (Django,Flask)) or Middleware setvice (API)  <-Backend(Respond back to Front End with data Request)

### Coding Languages
Front End - a. HTML - structure of the web application
            b.CSS - Language we use to style HTML structure - define the web layouts for webapp
            c.JS - add interactactivity to a website - DOM - Document Object Model

### Frame works - front end
ReactJS, VueJsm NextJS
back end - a. Python - server scripting langauage - Execute operations from the backend

### framework - Backend
Django - python based frameworks

### Version Control
- reference to hpw we store and manage our source code projects
- git - software that handles version control
- github.com - platform that offer GUI for Git Operations
- gitlab.com - enterprise level
- bitbucket.org - attlassian

### Terminal 
-this is what we use to communicate to our computersm git operation
git bash - windows

git init - intializes empty git folder for version management for your computer
git remote add origin repository link -conncts the local git folder to the githu platform repository

git status  - checks the files that are ready to be saved to github
red:not ready, green:ready
git add  - add the files to git for tracking
git commit  -m :"commit messsage"
git checkout -b branchname
git push -u origin branchname  - command that will push the work for local gitfolder to the repository on github

### DOM - Document Object Model
-Tree structure implementation of your HTML elements for the current page displayed in your browser
-browsers allow JS to interact with elements in the tree structure on routine

### Events on a webpage
document.addEventListener('event' , action)
the action is represented using functions

document.addEventListener('event' , function(){
    //executed
})


click - onPlay, onDrag, hold, hover, mouse,
submit - forms - very specific to forms
typing - keyup event,keyDown - events

### DOM method for selection
1.getElementById()
2.getElementsByTagName()
3.getElementByClassName()

Pseudo-selectors : specify the element to be styled if its with a group i.e a class