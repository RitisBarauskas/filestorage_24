

DB = {
    'categories': [
        {'id': 1, 'name': 'Documents', 'slug': 'documents'},
        {'id': 2, 'name': 'Images', 'slug': 'images'},
        {'id': 3, 'name': 'Videos', 'slug': 'videos'},
        {'id': 4, 'name': 'Audio', 'slug': 'audio'},
        {'id': 5, 'name': 'Archives', 'slug': 'archives'},
        {'id': 6, 'name': 'Others', 'slug': 'others'}
    ],
    'users': [
        {'id': 1, 'username': 'john_doe', 'email': 'john_doe@example.com', 'first_name': 'John', 'last_name': 'Doe'},
        {'id': 2, 'username': 'jane_smith', 'email': 'jane_smith@example.com', 'first_name': 'Jane', 'last_name': 'Smith'},
    ],
    'tags': [
        {'id': 1, 'name': 'Travel', 'slug': 'travel'},
        {'id': 2, 'name': 'Work', 'slug': 'work'},
        {'id': 3, 'name': 'Personal', 'slug': 'personal'},
    ],
    'metadata': [
        {'id': 1, 'name': 'Passport', 'category_id': 1, 'is_public': False, 'user_id': 1, 'tags': [1, 2], 'description': 'John\'s passport document.'},
        {'id': 2, 'name': 'Vacation Photos', 'category_id': 2, 'is_public': True, 'user_id': 1, 'tags': [1], 'description': 'Photos from John\'s vacation.'},
        {'id': 3, 'name': 'Project Presentation', 'category_id': 1, 'is_public': False, 'user_id': 2, 'tags': [2], 'description': 'Presentation for the work project.'},
        {'id': 4, 'name': 'Family Video', 'category_id': 3, 'is_public': True, 'user_id': 1, 'tags': [3], 'description': 'Family gathering video.'},
        {'id': 5, 'name': 'Music Playlist', 'category_id': 4, 'is_public': False, 'user_id': 2, 'tags': [2, 3], 'description': 'Playlist of favorite songs.'},
        {'id': 6, 'name': 'Backup Archive', 'category_id': 5, 'is_public': True, 'user_id': 1, 'tags': [1], 'description': 'Backup of important files.'},
        {'id': 7, 'name': 'Miscellaneous Notes', 'category_id': 6, 'is_public': False, 'user_id': 2, 'tags': [3], 'description': 'Various personal notes.'},
        {'id': 8, 'name': 'Work Documents', 'category_id': 1, 'is_public': True, 'user_id': 1, 'tags': [2], 'description': 'Documents related to work.'},
        {'id': 9, 'name': 'Birthday Celebration', 'category_id': 2, 'is_public': False, 'user_id': 2, 'tags': [3], 'description': 'Photos from Jane\'s birthday celebration.'},
        {'id': 10, 'name': 'Travel Itinerary', 'category_id': 1, 'is_public': True, 'user_id': 1, 'tags': [1], 'description': 'Itinerary for upcoming travel.'},
        {'id': 11, 'name': 'Fitness Tracker', 'category_id': 6, 'is_public': False, 'user_id': 2, 'tags': [2], 'description': 'Notes on fitness progress.'},
        {'id': 12, 'name': 'Cooking Recipes', 'category_id': 6, 'is_public': True, 'user_id': 1, 'tags': [3], 'description': 'Collection of favorite recipes.'},
        {'id': 13, 'name': 'Travel Journal', 'category_id': 1, 'is_public': False, 'user_id': 2, 'tags': [1], 'description': 'Journal of travel experiences.'},
        {'id': 14, 'name': 'Work Contracts', 'category_id': 1, 'is_public': True, 'user_id': 1, 'tags': [2], 'description': 'Contracts related to work.'},
        {'id': 15, 'name': 'Photography Portfolio', 'category_id': 2, 'is_public': False, 'user_id': 2, 'tags': [3], 'description': 'Portfolio of photography work.'}
    ]
}
