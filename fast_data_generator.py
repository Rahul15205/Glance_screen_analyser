import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
from faker import Faker

# Set seeds for reproducibility
np.random.seed(42)
random.seed(42)
fake = Faker()

def generate_fast_data():
    """Generate optimized synthetic data for Power BI - much faster!"""
    
    # Configuration - small dataset for fast generation
    NUM_USERS = 500
    NUM_CONTENT = 100
    NUM_DAYS = 14
    AVG_ENGAGEMENTS_PER_DAY = 1000
    
    print("Generating fast synthetic data for Power BI...")
    
    # Categories and other constants
    categories = ['Sports', 'News', 'Entertainment', 'Fashion', 'Tech', 'Food', 'Travel', 'Health']
    cities = ['Mumbai', 'Delhi', 'Bangalore', 'Chennai', 'Kolkata', 'Hyderabad', 'Pune', 'Ahmedabad']
    device_types = ['Android_Budget', 'Android_Flagship', 'iOS']
    age_groups = ['18-24', '25-34', '35-44', '45-54', '55+']
    
    # 1. Generate Users (fast)
    print("1. Generating users...")
    users_data = {
        'user_id': [f'user_{i+1:06d}' for i in range(NUM_USERS)],
        'age_group': np.random.choice(age_groups, NUM_USERS, p=[0.3, 0.35, 0.2, 0.1, 0.05]),
        'city': np.random.choice(cities, NUM_USERS),
        'device_type': np.random.choice(device_types, NUM_USERS, p=[0.5, 0.3, 0.2]),
        'gender': np.random.choice(['Male', 'Female'], NUM_USERS, p=[0.6, 0.4])
    }
    
    # Generate registration dates
    start_date = datetime.now() - timedelta(days=730)  # 2 years ago
    end_date = datetime.now()
    date_range = (end_date - start_date).days
    random_days = np.random.randint(0, date_range, NUM_USERS)
    users_data['registration_date'] = [start_date + timedelta(days=int(d)) for d in random_days]
    
    users_df = pd.DataFrame(users_data)
    
    # 2. Generate Content (fast)
    print("2. Generating content...")
    content_data = {
        'content_id': [f'content_{i+1:06d}' for i in range(NUM_CONTENT)],
        'category': np.random.choice(categories, NUM_CONTENT),
        'content_type': np.random.choice(['Image', 'Video', 'Article'], NUM_CONTENT, p=[0.5, 0.3, 0.2])
    }
    
    # Generate content creation dates
    content_start = datetime.now() - timedelta(days=180)  # 6 months ago
    content_date_range = (datetime.now() - content_start).days
    content_random_days = np.random.randint(0, content_date_range, NUM_CONTENT)
    content_data['created_date'] = [content_start + timedelta(days=int(d)) for d in content_random_days]
    content_data['title'] = [f"Content Title {i+1}" for i in range(NUM_CONTENT)]
    
    content_df = pd.DataFrame(content_data)
    
    # 3. Generate Engagement Data (optimized)
    print("3. Generating engagement data...")
    
    total_engagements = NUM_DAYS * AVG_ENGAGEMENTS_PER_DAY
    
    # Pre-generate all random data at once (much faster)
    engagement_data = {
        'user_id': np.random.choice(users_df['user_id'], total_engagements),
        'content_id': np.random.choice(content_df['content_id'], total_engagements),
    }
    
    # Generate timestamps
    base_date = datetime.now() - timedelta(days=NUM_DAYS)
    random_days = np.random.randint(0, NUM_DAYS, total_engagements)
    hour_probs = np.array([
        0.02, 0.01, 0.01, 0.01, 0.02, 0.03, 0.05, 0.08, 0.12, 0.10, 
        0.06, 0.05, 0.04, 0.04, 0.03, 0.04, 0.05, 0.08, 0.12, 0.10, 
        0.08, 0.06, 0.04, 0.03
    ])
    hour_probs = hour_probs / hour_probs.sum()  # Normalize to sum to 1
    random_hours = np.random.choice(24, total_engagements, p=hour_probs)
    random_minutes = np.random.randint(0, 60, total_engagements)
    
    timestamps = []
    for i in range(total_engagements):
        ts = base_date + timedelta(days=int(random_days[i]), hours=int(random_hours[i]), minutes=int(random_minutes[i]))
        timestamps.append(ts)
    
    engagement_data['timestamp'] = timestamps
    engagement_data['hour'] = [ts.hour for ts in timestamps]
    engagement_data['date'] = [ts.date() for ts in timestamps]
    
    # Generate dwell times
    base_dwell = np.random.exponential(3, total_engagements)
    engagement_data['dwell_time'] = np.clip(base_dwell, 0.5, 30)
    
    # Add category info by merging with content
    engagement_df = pd.DataFrame(engagement_data)
    engagement_df = engagement_df.merge(content_df[['content_id', 'category', 'content_type']], on='content_id', how='left')
    
    # Add user info by merging with users
    engagement_df = engagement_df.merge(users_df[['user_id', 'age_group', 'city', 'device_type']], on='user_id', how='left')
    
    # Generate engagement actions
    like_prob = (engagement_df['dwell_time'] > 2) * 0.3
    share_prob = (engagement_df['dwell_time'] > 5) * 0.1
    comment_prob = (engagement_df['dwell_time'] > 1) * 0.05
    
    has_like = np.random.random(len(engagement_df)) < like_prob
    has_share = np.random.random(len(engagement_df)) < share_prob
    has_comment = np.random.random(len(engagement_df)) < comment_prob
    
    engagement_df['has_like'] = has_like
    engagement_df['has_share'] = has_share
    engagement_df['has_comment'] = has_comment
    engagement_df['engagement_score'] = has_like.astype(int) + has_share.astype(int) * 3 + has_comment.astype(int) * 5
    
    actions = []
    for i in range(len(engagement_df)):
        action_list = []
        if has_like[i]:
            action_list.append('like')
        if has_share[i]:
            action_list.append('share')
        if has_comment[i]:
            action_list.append('comment')
        actions.append(','.join(action_list) if action_list else 'view')
    
    engagement_df['actions'] = actions
    
    print(f"Generated {len(users_df)} users")
    print(f"Generated {len(content_df)} content items")
    print(f"Generated {len(engagement_df)} engagement records")
    
    return users_df, content_df, engagement_df

if __name__ == "__main__":
    users_df, content_df, engagement_df = generate_fast_data()
    
    # Create directories
    import os
    os.makedirs('data', exist_ok=True)
    os.makedirs('powerbi_data', exist_ok=True)
    
    # Save basic data
    users_df.to_csv('data/users.csv', index=False)
    content_df.to_csv('data/content.csv', index=False)
    engagement_df.to_csv('data/engagement.csv', index=False)
    
    # Save Power BI optimized data
    users_df.to_csv('powerbi_data/dim_users.csv', index=False)
    content_df.to_csv('powerbi_data/dim_content.csv', index=False)
    engagement_df.to_csv('powerbi_data/fact_engagement.csv', index=False)
    
    print("\nData generation complete!")
    print("Files saved in both 'data/' and 'powerbi_data/' directories")
    print("Ready for Power BI import!")
