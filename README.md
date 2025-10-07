Sawgger docs for the application:
<img width="1331" height="846" alt="Screenshot 2025-10-07 201453" src="https://github.com/user-attachments/assets/81a73c98-d4bb-4903-a850-ca6504b2fefa" />

<img width="1321" height="652" alt="image" src="https://github.com/user-attachments/assets/37ae4ce1-f818-44f7-a9e1-7ff7da9d933b" />

schema:
<img width="1917" height="975" alt="image" src="https://github.com/user-attachments/assets/22bb20fb-abc9-4214-9144-889d87b68391" />

GET /api/recipes

List all recipes (paginated).

Query Parameters

Name	Type	Default	Description
limit	int	10	Max results per page
page	int	0	Page number 

GET /api/recipes/search

Search recipes with filters.

Query Parameters

Name	Description	Example
title	Partial match on recipe title	title=pie
cuisine	Filter by cuisine	cuisine=Italian
calories	Compare calories (<, >, <=, >=, =)	calories<=400
rating	Compare rating (<, >, <=, >=, =)	rating>=4.5
limit	Max results (1–200)	limit=50
