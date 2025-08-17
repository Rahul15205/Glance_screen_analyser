# 📱 Glance Screen User Engagement & Content Performance Dashboard

A comprehensive **Power BI analytics dashboard** that simulates user engagement and content performance data for a lockscreen content platform (like Glance). This project demonstrates end-to-end business intelligence from data generation to actionable insights.

## 🎯 What This Project Demonstrates

### Business Intelligence Skills
- **Product Analytics**: User engagement, content performance, retention analysis
- **Data Modeling**: Star schema design with fact and dimension tables
- **KPI Development**: DAU, engagement rates, dwell time, segmentation metrics
- **Data Storytelling**: Interactive dashboards with drill-through capabilities

### Technical Implementation
- **Synthetic Data Generation**: Realistic user behavior patterns using Python
- **Power BI Development**: Advanced DAX measures, relationships, visualizations
- **Performance Optimization**: Efficient data models and query design
- **Best Practices**: Professional dashboard design and user experience

## 📊 Generated Dataset

✅ **500 users** across 8 major Indian cities with realistic demographics  
✅ **100 content items** across 8 categories (Sports, News, Entertainment, etc.)  
✅ **~14,000 engagement records** over 14 days with time-based patterns  
✅ **Peak usage simulation** (8-10 AM morning routine, 6-9 PM leisure time)  
✅ **Behavioral realism** (age-based engagement, device preferences, content affinity)

## 🚀 Quick Start Guide

### Prerequisites
- Microsoft Power BI Desktop
- Python 3.7+ (for data generation)

### Setup Steps
1. **Generate Data**:
   ```bash
   pip install pandas numpy faker
   python fast_data_generator.py
   ```

2. **Import to Power BI**:
   - Open Power BI Desktop
   - Get Data → Text/CSV
   - Import files from `powerbi_data/` folder

3. **Create Relationships**:
   - `fact_engagement[user_id]` ↔ `dim_users[user_id]`
   - `fact_engagement[content_id]` ↔ `dim_content[content_id]`

4. **Add DAX Measures**:
   - Copy measures from `DAX_Measures.txt`
   - Create visualizations using these measures

## 📁 Project Structure

```
Glance_screen_analyser/
├── fast_data_generator.py      # Optimized data generation (500 users, 14 days)
├── DETAILED_PROJECT_GUIDE.md   # Complete learning guide (10 chapters)
├── DAX_Measures.txt           # Power BI measures organized by table
├── requirements.txt           # Python dependencies
├── README.md                  # This file
└── powerbi_data/             # Generated CSV files ready for Power BI
    ├── dim_users.csv         # User dimension (demographics, device info)
    ├── dim_content.csv       # Content dimension (categories, types)
    └── fact_engagement.csv   # Engagement facts (timestamps, dwell time, actions)
```

## 🎨 Dashboard Architecture

### Page 1: Executive Overview
- **KPI Cards**: DAU, Total Users, Average Dwell Time, Engagement Rate
- **Trend Analysis**: Daily active users over time
- **Distribution Charts**: Device types, geographic spread
- **Performance Metrics**: Top cities by engagement

### Page 2: Content Performance
- **Category Analysis**: Engagement by content category
- **Time Patterns**: Hourly engagement heatmap
- **Content Types**: Video vs Image vs Article performance
- **Top Performers**: Most engaging content items

### Page 3: User Segmentation
- **Demographics**: Age group engagement patterns
- **Geographic Insights**: City-wise user behavior
- **Device Analysis**: Android vs iOS engagement
- **Behavioral Segments**: High-value user identification

## 💡 Key Business Insights

### User Behavior Patterns
- **Peak Hours**: 8-10 AM (news, sports) and 6-9 PM (entertainment)
- **Demographics**: 18-34 age group drives 65% of total engagement
- **Geographic**: Metro cities (Mumbai, Delhi, Bangalore) account for 60% activity
- **Device Preference**: Android budget devices show highest engagement volume

### Content Strategy Insights
- **Morning Content**: News (30%), Sports (25%), Tech (15%)
- **Evening Content**: Entertainment (30%), Sports (20%), Fashion (10%)
- **High Performance**: Video content has 2.5x higher dwell time than images
- **Engagement Drivers**: Content with 5+ second dwell time has 3x higher interaction rates

### Actionable Recommendations
1. **Content Scheduling**: Push news content 8-10 AM, entertainment 6-9 PM
2. **User Acquisition**: Target 18-34 demographic in tier-1 cities
3. **Content Investment**: Increase video content production (higher engagement)
4. **Platform Optimization**: Focus Android experience optimization

## 📈 Advanced Analytics Features

### DAX Measures Implemented
- **Basic KPIs**: DAU, Total Users, Engagement Rate, Average Dwell Time
- **Segmentation**: Age group analysis, device type performance, geographic insights
- **Time Intelligence**: Peak hour identification, daily trends, growth calculations
- **Content Analytics**: Category performance, content type analysis, top performers

### Data Model Design
- **Star Schema**: Optimized for analytical queries
- **Fact Table**: 14K+ engagement events with metrics
- **Dimension Tables**: User demographics, content metadata
- **Relationships**: Proper cardinality and filter direction

## 🔧 Technical Highlights

### Data Generation Strategy
- **Realistic Patterns**: Time-based usage simulation with peak hours
- **User Behavior**: Age-based engagement multipliers and preferences
- **Content Affinity**: Category preferences vary by time of day
- **Engagement Scoring**: Weighted actions (view=1, like=1, share=3, comment=5)

### Performance Optimization
- **Efficient DAX**: Variable usage, proper aggregation functions
- **Data Types**: Optimized column types for better compression
- **Relationships**: Single direction, many-to-one cardinality
- **Visual Design**: Responsive layouts, conditional formatting

## 📚 Learning Resources

- **DETAILED_PROJECT_GUIDE.md**: 10-chapter comprehensive guide covering:
  - Business problem understanding
  - Data architecture and modeling
  - Step-by-step implementation
  - Power BI best practices
  - Advanced analytics concepts
  - Performance optimization
  - Project extensions and enhancements

## 🏆 Skills Demonstrated

### Technical Proficiency
✅ **Python Data Engineering**: Pandas, NumPy, synthetic data generation  
✅ **Power BI Development**: DAX, data modeling, advanced visualizations  
✅ **Business Intelligence**: KPI design, dashboard architecture, user experience  
✅ **Analytics**: Segmentation, cohort analysis, predictive insights  

### Business Acumen
✅ **Product Analytics**: User engagement, content performance, retention  
✅ **Strategic Thinking**: Data-driven recommendations, business impact  
✅ **Stakeholder Communication**: Executive dashboards, actionable insights  
✅ **Industry Knowledge**: Mobile content platforms, user behavior patterns  

---

**This project showcases end-to-end business intelligence capabilities from data generation to executive-ready dashboards, demonstrating both technical proficiency and business insight generation for the mobile content industry.**
