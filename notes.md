1. when the fastapi app is initiated it starts with a main page router which is https://127.0.0.0.1:8000 as base url.
2. this is the landing page of our app
3. the decorator is listed as a get api because it simply fetches the html css and js bundle
4. now when the user submits the form the data is teken from a form object through an html form tag ... which triggers the http://127.0.0.0.1:8000/generate-url end point and makes the browser send an http request to the server. which was instantiated by uvicorn
5. the http request is received by the endpoint ... and the form() object unpacks the values sent in the request as headers and is then passed into the function
6. the output of the function is then populated inside the html of the file named "index.html" and then that is sent to the endpoint "/generate-url" on the frontend
7. now the updated page the user sees is a completely fresh piece of html before ... basically the DOM has been refreshed

workflow

1. users accesses the home page
2. the base url hits a get api on the server
3. the endpoint returns an html to the user
4. user fills in a form and submits
5. form object when submitted generates an http request
6. browser sends the request to the server
7. server returns the "updated" html or the "new" html as a response which has the output embedded inside it
8. user then simply copies the same for his purpose
9. user is now at "{base_url}/generate-url"
what I don't understand is what made the url change on the user end ? like who changed the url ? was it the browser ? or the frontend code ? whoever it is ... what stops the url to change in the case where we user the fetch() api through js ?

The browser makes the url change.

fastapi acts like a router

polished notes

1. when I activate the server the port "8000" is reserved for the host which is "127.0.0.0.1" or the "localhost" which is requested by uvicorn + the os ?? I don't there is some kind of contract going on
2. now the server is listening with the information of all the functions being mapped out on there registered endpoints
3. when the user hits the url at the frontend then the browser makes an http request which is sent to the server on the home directory which is at "/"
4. the server receives the request with headers and routes it to the home api
5. the function sitting at that route does its thing and returns an html + css and js bundle to be rendered by the user's browser
6. now the user receives the response .... which can be anything - media(photo video), text, json, html.
7. the type of the content is informed by the browser to the server and the response data type is responded within the response headers as well ... so that the browser knows what to do with it
8. now the user goes ahead and submits the form and provides the inputs are collected by the html form object and is sent to the server through an action attribute which triggers an http request in which the user input is captured.
9. the http string reaches the server ... is passed on to the endpoint ... is extracted by the form() object and processed by the function.
10. now when it comes to returning it uses the jinja2templates object to populate the html and send it back


observations

1. fastapi's "app" decorator is for route registering and documentation
2. the url bar inside a browser is reserved for navigation of a web app
3. thus there is no way a post api can be accessed through a frontend browser