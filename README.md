# Project Reflection

## Writing Maintainable, Readable, and Adaptable Programs

In order to develop programs that are easy to maintain, read, and update, it is essential to follow good programming practices such as modular design, naming conventions, code comments, and reusable functions. A fundamental principle of modular programming is dividing a program into distinct, self-contained modules that perform specific tasks. This makes programs simpler to comprehend, debug, and change since only the relevant section needs modification without impacting other parts of the program.Python enables modular programming through the ability to store code in separate files and then import them into your application (Python Software Foundation, n.d.). 

In my first project, I created a Python CRUD module that established communication with a MongoDB database through PyMongo. The module included methods that can be used to perform database operations, thereby removing the need to communicate directly with MongoDB from the main application. While working on my second project, the interactive dashboard, I was able to import my CRUD module and use its functionality to connect to and query data from the Austin Animal Center Outcomes dataset. This allowed me to devote my energy to building out the dashboard's interactive elements, specifically its data table, filtering options, and geolocation map, rather than recreating code to connect to the database and fetch data.

**One of the largest benefits of this solution is how clearly it separates concerns between the database and the dashboard**. The CRUD module was responsible for communicating with the database, and the Dash framework handled the dashboard’s user interface and interactions. This separation made the program more maintainable because updates to database operations could be easily made within the CRUD module without needing to make significant updates to the dashboard itself. It also made the program more readable because it separated the database queries from the code that updated the dashboard. 

Finally, the ability to reuse the module reduced duplication and simplified debugging. This reflects some of the key principles of modular programming, such as breaking an application into small, individually managed pieces (Python Software Foundation, n.d.). Moving forward, I could reuse my CRUD Python module for several future projects that require connecting to a database. For instance, it could be used for a website, an inventory tracker, a customer database, or an analytics tool. By adjusting the connection details and modifying the queries for the desired collection, I could reuse the same basic functionality for other applications. I could also expand the module’s capabilities to include additional functionality like input validation, exception handling, and authentication improvements, making it suitable for even more complex projects. 

Ultimately, working with a reusable CRUD module showed me the value of writing code with scalability and maintainability in mind. Instead of creating every application from the ground up, modular programming enables us to leverage existing codebases to create better-organized, easier-to-maintain, and more scalable programs.

## Approaching Problems as a Computer Scientist

I think about what the user wants, what they want to achieve, how to split the problem into pieces, and then think about how to piece it all together before I start coding. The point is not to just code an answer, but to first think about the problem and how best to solve it, what technologies would be most suitable, and how to implement a solution in a way that will create a well-functioning and manageable app for the client. 

My process started when I was given the Grazioso Salvare project, which asked me to figure out which dogs at the Austin Animal Center Outcomes dataset might be good candidates for dog rescue work. The main issue was creating a database-based application that could pull, filter, and show data from the dataset. First, I used MongoDB to work with and query the data set. Then, I created a Python CRUD module using PyMongo to reuse database functions. Finally, in Project Two, I made the CRUD module work with a Dash dashboard that featured an interactive table, filtering features, and a map showing geolocation data. By breaking the problem down into pieces, I was able to work on each part individually and then put it all together.

One notable difference between this project and the other projects I’ve done in the past was that I had to base my solution on a client’s business goals. With other programming projects, I typically coded an algorithm or function, learned a new concept, or made an app to demonstrate a technical skill. The project at Grazioso Salvare helped me think about what the end user would need from the application and how the data could help the organization make better decisions. Rather than just pulling information out of the database, I had to decide what information to filter, sort, and show on the dashboard. This meant I had to pay closer attention to requirements analysis, integration, and user experience. The Dash callbacks were essential since they let the dashboard react to user input and display new information (Plotly, n.d.). In future projects, I would follow a similar requirements-based and modular approach to building databases for different clients. I would start by identifying what the client wants to achieve, figuring out what information needs to be saved, and how the users will access and use that data. Then, I would design a suitable database schema, link related pieces of data together, and create reusable code to interact with the database. As MongoDB (n.d.) states, the database should be structured based on how the application will use the data in order to maximize efficiency and flexibility. Furthermore, I would add additional testing, documentation, data validation, and security measures to my workflow. I would also check in with the client more often so we could address any changing requirements. These practices would help me catch problems early, minimize rework, and build applications that can scale with future needs.


## What computer scientists do and why it matters

Overall, the Grazioso Salvare project reinforced my understanding that computer science involves more than writing functional code; it requires applying technical knowledge to solve practical problems. By combining requirements analysis, database design, modular programming, and user-centered development, I was able to create an application that addressed a specific organizational need. Moving forward, I will apply these principles to develop software solutions that are reliable, adaptable, and useful to the people who depend on them.

The Grazioso Salvare project showed how computer science can help with actual operations at an organization. They needed a better way to spot dogs that fit different rescue training needs. I put together a MongoDB interface that connects to a Dash dashboard pulling from the Austin Animal Center Outcomes data. Users can filter records and see locations for selected animals without sorting through piles of information by hand. It seems like this cuts down time on the manual work so more attention goes to evaluating the candidates themselves. 

Computer scientists end up doing more than just writing code in most cases. They look at requirements and build algorithms that turn messy problems into workable tools across fields like science or business. I think the main value shows up when these tools actually improve how things get done day to day. 

The reusable Python part I created makes updates simpler if the needs shift later on. That part is easy to miss at first but it keeps things from getting stuck. Some people might see the dashboard as just a nice extra while others focus on the database side. The whole thing left me wondering if there are other angles that could help even more but I did not explore those here.


## References

MongoDB. (n.d.). CRUD operations: PyMongo driver. MongoDB Documentation.   
[https://www.mongodb.com/docs/languages/python/pymongo-driver/current/crud/]

MongoDB. (n.d.). Designing your schema. MongoDB Documentation.   
[https://www.mongodb.com/docs/manual/data-modeling/schema-design-process/]

Python Software Foundation. (n.d.). 6. Modules. Python documentation.   
[https://docs.python.org/3/tutorial/modules.html]

Plotly. (n.d.). Part 2: Adding interactivity. Dash documentation.   
[https://dash.plotly.com/basic-callbacks]

U.S. Bureau of Labor Statistics. (n.d.). Computer and information research scientists. Occupational Outlook Handbook.   
[https://www.bls.gov/ooh/computer-and-information-technology/computer-and-information-research-scientists.htm]

