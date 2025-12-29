# 🌍 Weekend Getaway Ranker

A Python-based recommendation engine that ranks the best weekend destinations in India based on distance(proximity), ratings, and popularity using the Kaggle Travel Dataset.

## 📋 Overview

This project analyzes travel data from India's must-see places and recommends ideal weekend getaway destinations from any source city. The algorithm uses a **proximity-based scoring system** that considers:

- **Proximity** (40% weight): Prioritizes destinations in the same city, state, or zone
- **Rating** (35% weight): Favors highly-rated attractions based on Google reviews
- **Popularity** (25% weight): Considers review volume (number of Google reviews)

## 🎯 Key Features

- **Proximity-Based Ranking**: Smart scoring based on geographical closeness (City → State → Zone)
- **Multi-factor Algorithm**: Balances proximity, quality, and popularity
- **Colorful Console Output**: Enhanced terminal display with ANSI color codes
- **Top 5 Recommendations**: Curated list of best weekend destinations
- **Comprehensive Data**: Includes entrance fees, weekly offs, best visiting times, and more

## 📊 Dataset

Uses the Kaggle dataset: [Travel Dataset - Guide to India's Must-See Places](https://www.kaggle.com/datasets/saketk511/travel-dataset-guide-to-indias-must-see-places)

**Dataset includes 325 destinations** covering:
- Northern, Southern, Eastern, Western, Central, and North Eastern zones
- 28+ states and union territories
- Multiple attraction types: Temples, Forts, Beaches, Museums, National Parks, etc.

### Dataset Columns:
- Zone, State, City, Name, Type
- Establishment Year
- Time needed to visit (hours)
- Google review rating
- Entrance Fee (INR)
- Airport within 50km radius
- Weekly Off
- Significance
- DSLR Allowed
- Number of Google reviews (in lakhs)
- Best Time to visit

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. **Clone the repository**:
```bash
git clone https://github.com/yourusername/weekend-getaway-ranker.git
cd weekend-getaway-ranker
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Download the dataset**:
   - Get updated the dataset from [Kaggle](https://www.kaggle.com/datasets/saketk511/travel-dataset-guide-to-indias-must-see-places)
   - Save as `travel_data.csv` in the project root directory

## 💻 Usage

### Basic Usage

Run the script to get recommendations for predefined cities:

```bash
python weekend_ranker.py
```

By default, the script generates recommendations for: **Delhi**, **Mumbai**, **Bengaluru**, **Kolkata**, and **Balurghat**

### Custom Usage

Modify the `source_cities` list in `main()` function:

```python
source_cities = ["Delhi", "Mumbai", "Bengaluru"]  # Your cities here
```

Or use the ranking function directly:

```python
import pandas as pd
from weekend_ranker import rank_weekend_destinations

df = pd.read_csv("travel_data.csv")
results = rank_weekend_destinations("Pune", df)
print(results)
```

## 📈 Algorithm Details

### Proximity Scoring System

The algorithm uses a **tiered proximity scoring** approach:

| Proximity Level | Score | Description |
|----------------|-------|-------------|
| **Same City** | 1.0 | Attractions within the source city |
| **Same State** | 0.8 | Different city, same state |
| **Same Zone** | 0.6 | Different state, same zone |
| **Different Zone** | 0.0 | Filtered out (too far for weekend) |

### Final Score Formula

```
Final Score = (Proximity × 0.40) + 
              (Rating × 0.35) + 
              (Popularity × 0.25)
```

Where:
- **Proximity Score**: Based on geographical closeness (0.6 - 1.0)
- **Rating Score**: Normalized Google rating (0 - 1.0)
- **Popularity Score**: Normalized review count (0 - 1.0)

### Rating Normalization
```
Rating Score = Google Review Rating / 5.0
```

### Popularity Normalization
```
Popularity Score = Reviews (lakhs) / Maximum Reviews (lakhs)
```

## 📋 Sample Output

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px; max-width: 100%;">
  <img src="./output/1.png" width="50%" >
  <img src="./output/2.png" width="50%" >
</div>

## 📁 Project Structure

```
weekend-getaway-ranker/
│
├── weekend_ranker.py          # Main recommendation engine
├── requirements.txt           # Python dependencies
├── travel_data.csv           # Dataset (download from Kaggle)
├── README.md                 # This file
└── .gitignore               # Git ignore file
```

## 🔧 Configuration

You can customize the algorithm by modifying these constants in `weekend_ranker.py`:

```python
PROXIMITY_WEIGHT = 0.40    # Proximity importance (40%)
RATING_WEIGHT = 0.35       # Rating importance (35%)
POPULARITY_WEIGHT = 0.25   # Popularity importance (25%)
TOP_N = 5                  # Number of recommendations
```

## 📊 Output Information

Each recommendation includes:
- **Name**: Attraction name
- **City, State, Zone**: Location details
- **Type**: Attraction category (Temple, Fort, Beach, etc.)
- **Significance**: Historical/cultural importance
- **Weekly Off**: Closed days
- **Best Time to Visit**: Recommended visiting period
- **Google Review Rating**: User rating (0-5)
- **Number of Reviews**: Review volume in lakhs
- **Recommendation Score**: Composite score (0-1)

## 🎨 Features

### Color-Coded Output
The script uses ANSI color codes for enhanced readability:
- 🟢 Green: City names and headers
- 🔵 Blue: Source city highlights
- 🔴 Red: Warnings and closed days
- 🟡 Yellow: Separators
- 🔷 Cyan: Attraction names

### Smart Filtering
- Automatically filters out destinations in different zones
- Prioritizes nearby attractions for realistic weekend trips
- Removes source city from recommendations

## 📝 Sample Cities Coverage

The dataset includes attractions from major Indian cities:
- **North**: Delhi, Chandigarh, Amritsar, Jaipur, Agra, Shimla, Manali
- **South**: Bangalore, Chennai, Hyderabad, Kochi, Mysore, Goa
- **East**: Kolkata, Bhubaneswar, Puri, Guwahati, Gangtok
- **West**: Mumbai, Ahmedabad, Pune, Udaipur, Vadodara
- **Central**: Bhopal, Indore, Khajuraho, Gwalior

## 🙏 Acknowledgments

- **Dataset**: [Saket Kumar's Travel Dataset on Kaggle](https://www.kaggle.com/datasets/saketk511/travel-dataset-guide-to-indias-must-see-places)
- Proximity-based scoring algorithm for realistic weekend travel

## Author

**Ranoshis Das**  
B.Tech CSE (Data Science)  
Backend & Android Developer

* GitHub: [https://github.com/RanoshisDas](https://github.com/RanoshisDas)
* Portfolio: [https://ranoshisdas.me](https://ranoshisdas.me)

---