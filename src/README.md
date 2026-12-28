# Mergington High School Activities API

A super simple FastAPI application that allows students to view and sign up for extracurricular activities.

## Features

- View all available extracurricular activities
- Paginate the activity list
- Sign up for activities

## Getting Started

1. Install the dependencies:

   ```
   pip install fastapi uvicorn
   ```

2. Run the application:

   ```
   python app.py
   ```

3. Open your browser and go to:
   - API documentation: http://localhost:8000/docs
   - Alternative documentation: http://localhost:8000/redoc

## API Endpoints

| Method | Endpoint                                                          | Description                                                          |
| ------ | ----------------------------------------------------------------- | -------------------------------------------------------------------- |
| GET    | `/activities`                                                     | Get all activities, optionally paginated                            |
| POST   | `/activities/{activity_name}/signup?email=student@mergington.edu` | Sign up for an activity                                              |

Pagination uses 1-based `page` and `page_size` query parameters. When either
parameter is supplied, the missing parameter defaults to `page=1` or
`page_size=10`. The maximum page size is 100; invalid values return HTTP 422.

For example, `GET /activities?page=2&page_size=3` returns:

```json
{
  "activities": {
    "Basketball Team": {
      "description": "Practice basketball skills and compete in team games",
      "schedule": "Mondays and Thursdays, 4:00 PM - 6:00 PM",
      "max_participants": 15,
      "participants": []
    },
    "Soccer Club": {
      "description": "Train as a team and participate in soccer matches",
      "schedule": "Tuesdays and Fridays, 4:00 PM - 5:30 PM",
      "max_participants": 20,
      "participants": []
    },
    "Art Club": {
      "description": "Explore drawing, painting, and other visual art techniques",
      "schedule": "Wednesdays, 3:30 PM - 5:00 PM",
      "max_participants": 16,
      "participants": []
    }
  },
  "page": 2,
  "page_size": 3,
  "total": 9,
  "pages": 3
}
```

The activity values contain the same details as the unpaginated response. A
page beyond the available results returns an empty `activities` object. When
there are no activities, `total` and `pages` are both zero. Requests without
either pagination parameter continue to return the full activities dictionary
in its original format for existing clients.

## Data Model

The application uses a simple data model with meaningful identifiers:

1. **Activities** - Uses activity name as identifier:

   - Description
   - Schedule
   - Maximum number of participants allowed
   - List of student emails who are signed up

2. **Students** - Uses email as identifier:
   - Name
   - Grade level

All data is stored in memory, which means data will be reset when the server restarts.
