---
name: "ecommerce-product-analyzer"
description: "Comprehensive e-commerce product analysis for consumer purchasing decisions. Invoke when user needs product evaluation, comparison, or purchasing advice across multiple dimensions."
---

# E-commerce Product Analyzer

## Overview

This skill provides systematic analysis for consumer-grade e-commerce product purchasing decisions, offering comprehensive product evaluation capabilities across multiple core dimensions.

## Core Analysis Dimensions

### 1. Product Feature Parameter Comparison
- Technical specifications extraction and normalization
- **Feature-to-feature comparison matrix generation** (including common features and unique features)
- **Complete technical specifications** (including capacity, power, dimensions, weight, etc.)
- Performance metrics benchmarking
- Specification gap analysis

### 2. Price Range Analysis & Cost-Effectiveness Assessment
- **Use platform discounted prices (actual transaction prices)**
- Historical price tracking and trend analysis
- Market price positioning analysis
- Price-to-performance ratio calculation
- Value-for-money scoring algorithm
- **Include purchase links** (JD.com and Taobao)

### 3. Industry Certification & Quality Standards Compliance
- Certification verification (ISO, CE, FCC, RoHS, etc.)
- Quality standard compliance checking
- Safety and regulatory requirement validation
- Warranty and after-sales service analysis

### 4. Usage Scenario Matching Quantification
- User requirement profiling
- Scenario-product compatibility scoring
- Use case optimization recommendations
- Environmental factor consideration

### 5. Brand Analysis
- **Include mainstream major brands** (e.g., Midea, Airmate, Supor, Gree, Haier, etc.)
- Brand strength evaluation
- Market reputation analysis
- After-sales service quality assessment

## Output Requirements

### 1. Analysis Report Format
- **Generate complete analysis report in PDF format**
- Include detailed comparison data, chart analysis, and conclusion recommendations
- Provide HTML format report (can be printed to PDF via browser)
- Provide Markdown format report (for easy editing and conversion)

### 2. Report Content Requirements
- **Executive Summary**: Core conclusions and recommendations
- **Product Technical Specifications Comparison Table**: Complete technical parameters
- **Feature Difference Matrix**: Common features, unique features, missing features
- **Performance Scoring Comparison**: Multi-dimensional scoring table
- **Price Trend Analysis**: Historical price trends and discount analysis
- **Usage Scenario Matching**: Scenario scoring and recommendations
- **Comprehensive Recommendations**: Ranking and detailed recommendation reasons
- **Purchase Decision Suggestions**: Decision tree and purchase timing
- **Product Links**: JD.com and Taobao purchase links

### 3. Data Presentation Requirements
- Use tables for comparative data
- Use color coding to distinguish rating levels
- Highlight key information and recommendations
- Provide clear purchase links

## System Architecture

### Module Structure

```
┌─────────────────────────────────────────────────────────┐
│                    User Interface Layer                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │ Query Parser │  │  Result      │  │  Interactive │  │
│  │   Module     │  │  Visualizer  │  │  Recommender │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│                   Analysis Engine Layer                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │ Feature      │  │  Price       │  │  Certification│  │
│  │  Comparator  │  │  Analyzer    │  │   Validator   │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │ Scenario     │  │  Scoring     │  │  Report       │  │
│  │  Matcher     │  │  Engine      │  │  Generator    │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│                    Data Processing Layer                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │ Data         │  │  Knowledge   │  │  Normalization│  │
│  │  Collector   │  │   Base       │  │   Processor  │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│                   Data Sources Layer                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │   Taobao     │  │   JD.com     │  │  Certification│ │
│  │   Platform   │  │   Platform   │  │  Databases   │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
│  ┌──────────────┐  ┌──────────────┐                     │
│  │ Manufacturer │  │  Price       │                     │
│  │  Specs       │  │  Trackers    │                     │
│  └──────────────┘  └──────────────┘                     │
└─────────────────────────────────────────────────────────┘
```

## Data Model Design

### Product Data Model

```python
class Product:
    product_id: str
    name: str
    brand: str
    category: str
    specifications: Dict[str, Any]
    price_history: List[PricePoint]
    certifications: List[Certification]
    reviews: List[Review]
    availability: AvailabilityStatus
    warranty_info: WarrantyInfo

class Specification:
    parameter_name: str
    value: Union[str, int, float]
    unit: Optional[str]
    importance_weight: float
    category: str

class PricePoint:
    timestamp: datetime
    price: float
    currency: str
    source: str
    discount_percentage: Optional[float]

class Certification:
    name: str
    issuing_authority: str
    valid_until: Optional[datetime]
    verification_url: str
    status: CertificationStatus

class Review:
    review_id: str
    rating: float
    text: str
    verified_purchase: bool
    helpful_count: int
    timestamp: datetime
    sentiment_score: float
```

### Analysis Result Model

```python
class AnalysisResult:
    product_comparison: ProductComparison
    price_analysis: PriceAnalysis
    certification_report: CertificationReport
    scenario_matching: ScenarioMatching
    overall_score: float
    recommendation: Recommendation

class ProductComparison:
    feature_matrix: DataFrame
    performance_scores: Dict[str, float]
    specification_gaps: List[SpecGap]
    ranking: List[Tuple[str, float]]

class PriceAnalysis:
    current_prices: Dict[str, float]
    price_trends: Dict[str, List[PricePoint]]
    value_scores: Dict[str, float]
    market_positioning: Dict[str, str]
    best_deal_recommendation: str

class ScenarioMatching:
    user_requirements: UserRequirements
    compatibility_scores: Dict[str, float]
    scenario_optimization: List[ScenarioRecommendation]
    environmental_factors: Dict[str, float]
```

## Data Collection & Analysis Process

### Phase 1: Data Acquisition

1. **Product Identification**
   - Parse user query to extract product keywords
   - Extract price range from user query automatically
   - Search across Taobao and JD.com platforms
   - Filter products by identified price range
   - Identify candidate products (3-10 recommended)

2. **Data Scraping**
   - Extract product specifications from Taobao and JD
   - Gather pricing information from both platforms
   - Collect user reviews and ratings
   - Retrieve certification information
   - Capture warranty and service details

3. **Data Validation**
   - Cross-reference data between Taobao and JD
   - Identify and handle inconsistencies
   - Flag missing critical information
   - Verify data freshness

### Phase 2: Data Processing

1. **Normalization**
   - Standardize units of measurement
   - Normalize specification formats
   - Convert currencies to base currency
   - Standardize rating scales

2. **Feature Extraction**
   - Extract key technical parameters
   - Identify performance indicators
   - Categorize features by importance
   - Build feature vectors

3. **Knowledge Base Integration**
   - Match products to industry standards
   - Retrieve benchmark data
   - Access certification databases
   - Load historical price data

### Phase 3: Multi-Dimensional Analysis

1. **Feature Comparison**
   ```
   Score = Σ(weight_i × normalized_feature_i)
   where weight_i is importance weight for feature i
   ```

2. **Price Analysis**
   ```
   Value_Score = (Performance_Score / Price) × Market_Adjustment
   Market_Adjustment = f(category, brand_premium, seasonality)
   ```

3. **Certification Validation**
   - Verify certification authenticity
   - Check expiration dates
   - Assess certification relevance
   - Calculate compliance score

4. **Scenario Matching**
   ```
   Compatibility_Score = Σ(requirement_j × match_j × priority_j)
   where match_j is the degree of match for requirement j
   ```

### Phase 4: Synthesis & Reporting

1. **Score Aggregation**
   ```
   Overall_Score = w1×Feature_Score + w2×Value_Score + 
                   w3×Certification_Score + w4×Scenario_Score
   ```

2. **Recommendation Generation**
   - Rank products by overall score
   - Generate personalized recommendations
   - Provide decision support insights
   - Highlight trade-offs

3. **Report Generation**
   - Create comparison tables
   - Generate visualizations
   - Provide actionable insights
   - Include risk assessments

## Core Algorithm Models

### 1. Feature Scoring Algorithm

```python
def calculate_feature_score(product_specs, benchmark_specs, weights):
    """
    Calculate normalized feature score
    
    Args:
        product_specs: Dict of product specifications
        benchmark_specs: Dict of industry benchmarks
        weights: Dict of importance weights
    
    Returns:
        float: Normalized score (0-100)
    """
    score = 0.0
    total_weight = 0.0
    
    for feature, weight in weights.items():
        product_value = normalize_value(product_specs.get(feature, 0))
        benchmark_value = normalize_value(benchmark_specs.get(feature, 1))
        
        if is_higher_better(feature):
            feature_score = min(product_value / benchmark_value, 1.0)
        else:
            feature_score = min(benchmark_value / product_value, 1.0)
        
        score += feature_score * weight
        total_weight += weight
    
    return (score / total_weight) * 100 if total_weight > 0 else 0
```

### 2. Price Trend Analysis

```python
def analyze_price_trend(price_history, window_size=30):
    """
    Analyze price trend using moving average and volatility
    
    Args:
        price_history: List of (timestamp, price) tuples
        window_size: Size of moving average window
    
    Returns:
        dict: Trend analysis results
    """
    prices = [p[1] for p in sorted(price_history)]
    
    # Calculate moving average
    ma = calculate_moving_average(prices, window_size)
    
    # Calculate trend direction
    if len(ma) >= 2:
        trend = (ma[-1] - ma[0]) / ma[0]
    else:
        trend = 0
    
    # Calculate volatility
    volatility = calculate_volatility(prices)
    
    return {
        'current_price': prices[-1],
        'moving_average': ma[-1] if ma else None,
        'trend_direction': 'up' if trend > 0.05 else 'down' if trend < -0.05 else 'stable',
        'trend_percentage': trend * 100,
        'volatility': volatility,
        'is_good_buy': trend < 0 and volatility < 0.1
    }
```

### 3. Scenario Matching Algorithm

```python
def match_scenario(user_requirements, product_features):
    """
    Calculate scenario compatibility score using fuzzy matching
    
    Args:
        user_requirements: Dict of user requirements with priorities
        product_features: Dict of product features
    
    Returns:
        float: Compatibility score (0-100)
    """
    total_score = 0.0
    total_priority = 0.0
    
    for requirement, details in user_requirements.items():
        priority = details['priority']
        required_value = details['value']
        tolerance = details.get('tolerance', 0.1)
        
        product_value = product_features.get(requirement)
        
        if product_value is None:
            match_score = 0.0
        else:
            # Calculate match score with tolerance
            diff = abs(product_value - required_value)
            if diff <= required_value * tolerance:
                match_score = 1.0
            else:
                match_score = max(0, 1.0 - (diff / (required_value * tolerance)))
        
        total_score += match_score * priority
        total_priority += priority
    
    return (total_score / total_priority) * 100 if total_priority > 0 else 0
```

### 4. Certification Verification

```python
def verify_certifications(certifications, product_category):
    """
    Verify certifications and calculate compliance score
    
    Args:
        certifications: List of certification objects
        product_category: Product category for relevance check
    
    Returns:
        dict: Verification results
    """
    required_certs = get_required_certifications(product_category)
    optional_certs = get_optional_certifications(product_category)
    
    verification_results = {
        'required': [],
        'optional': [],
        'expired': [],
        'invalid': []
    }
    
    compliance_score = 0.0
    total_required = len(required_certs)
    
    for cert in certifications:
        if cert.name in required_certs:
            if is_valid_certification(cert):
                verification_results['required'].append(cert.name)
                compliance_score += 1.0 / total_required
            else:
                verification_results['invalid'].append(cert.name)
        elif cert.name in optional_certs:
            if is_valid_certification(cert):
                verification_results['optional'].append(cert.name)
            else:
                verification_results['expired'].append(cert.name)
    
    return {
        'results': verification_results,
        'compliance_score': compliance_score * 100,
        'has_all_required': len(verification_results['required']) == total_required
    }
```

### 5. Price Range Parser

```python
import re

def parse_price_range(query):
    """
    Extract price range from user query
    
    Args:
        query: User query string
    
    Returns:
        dict: Price range with min and max values
    """
    # Pattern for price range expressions
    patterns = [
        r'(\d+)\s*[-~到至]\s*(\d+)\s*元',  # "100-200元", "100~200元"
        r'(\d+)\s*元\s*以下',  # "100元以下"
        r'(\d+)\s*元\s*以内',  # "100元以内"
        r'(\d+)\s*元\s*以内',  # "100元以内"
        r'(\d+)\s*元\s*左右',  # "100元左右"
        r'(\d+)\s*元',  # "100元"
        r'预算\s*(\d+)',  # "预算100"
        r'(\d+)\s*k',  # "1k", "2k"
    ]
    
    for pattern in patterns:
        match = re.search(pattern, query, re.IGNORECASE)
        if match:
            groups = match.groups()
            
            # Handle "k" notation
            if 'k' in pattern.lower():
                values = [float(g) * 1000 for g in groups]
            else:
                values = [float(g) for g in groups]
            
            if len(values) == 2:
                # Range: "100-200元"
                return {'min': min(values), 'max': max(values)}
            elif '以下' in query or '以内' in query:
                # Upper limit: "100元以下"
                return {'min': 0, 'max': values[0]}
            elif '左右' in query:
                # Approximate: "100元左右" (±20%)
                center = values[0]
                return {'min': center * 0.8, 'max': center * 1.2}
            else:
                # Single price: "100元" (±10%)
                center = values[0]
                return {'min': center * 0.9, 'max': center * 1.1}
    
    # No price range found
    return None

def filter_by_price_range(products, price_range):
    """
    Filter products by price range
    
    Args:
        products: List of product objects
        price_range: Dict with 'min' and 'max' values
    
    Returns:
        list: Filtered products
    """
    if not price_range:
        return products
    
    filtered = []
    for product in products:
        current_price = product.get('current_price', 0)
        if price_range['min'] <= current_price <= price_range['max']:
            filtered.append(product)
    
    return filtered
```

## User Interaction Logic

### 1. Query Understanding

```
User Input → Natural Language Processing → Intent Classification
    ↓
Entity Extraction → Parameter Identification → Requirement Profiling
    ↓
Query Refinement → Clarification Questions (if needed)
```

### 2. Analysis Workflow

```
Start Analysis
    ↓
Collect Product Data → Validate Data → Process Data
    ↓
Multi-Dimensional Analysis → Score Calculation
    ↓
Generate Report → Present Results
    ↓
Interactive Refinement → Re-analyze (if requested)
```

### 3. Clarification Questions

When requirements are ambiguous, ask:
- **Budget Range**: What is your budget range?
- **Primary Use Case**: What is the primary use scenario?
- **Priority Features**: Which features are most important?
- **Brand Preference**: Do you have brand preferences?
- **Time Sensitivity**: When do you need to make the purchase?

## Performance Optimization Strategies

### 1. Caching Strategy

- **Product Data Cache**: Cache product specifications for 24 hours
- **Price Data Cache**: Cache price data for 1 hour (highly volatile)
- **Review Data Cache**: Cache review summaries for 6 hours
- **Certification Data Cache**: Cache certification info for 7 days (stable)

### 2. Parallel Processing

- Concurrent data collection from multiple sources
- Parallel feature extraction and normalization
- Simultaneous multi-dimensional analysis
- Batch processing for large product sets

### 3. Data Optimization

- Use incremental updates for price data
- Pre-compute benchmark values
- Store normalized feature vectors
- Implement data compression for large datasets

### 4. Algorithm Optimization

- Use vectorized operations (NumPy/Pandas)
- Implement early termination in comparisons
- Use approximate algorithms for large datasets
- Leverage GPU acceleration for ML models

### 5. Response Time Targets

- Simple product lookup: < 2 seconds
- Multi-product comparison: < 5 seconds
- Complex scenario analysis: < 10 seconds
- Full report generation: < 15 seconds

## Key Technology Selection

### Data Collection Layer

| Component | Technology | Rationale |
|-----------|-----------|-----------|
| Taobao Scraping | BeautifulSoup4 + Requests | Lightweight, flexible HTML parsing for Taobao |
| JD.com Scraping | BeautifulSoup4 + Requests | Lightweight, flexible HTML parsing for JD.com |
| Async Requests | aiohttp + asyncio | High-performance concurrent requests |
| Rate Limiting | tenacity + backoff | Respectful API usage |
| Data Storage | SQLite | Lightweight, suitable for local personal use |

### Data Processing Layer

| Component | Technology | Rationale |
|-----------|-----------|-----------|
| Data Manipulation | Pandas | Powerful tabular data operations |
| Numerical Computing | NumPy | Efficient vectorized operations |
| Text Processing | spaCy | Advanced NLP capabilities |
| Fuzzy Matching | fuzzywuzzy | Robust string similarity |
| Price Range Parser | Custom Regex | Extract price ranges from user queries |

### Analysis Engine Layer

| Component | Technology | Rationale |
|-----------|-----------|-----------|
| Scoring Algorithms | Custom Python | Tailored to business logic |
| Machine Learning | scikit-learn | Established ML library |
| Trend Analysis | statsmodels | Statistical modeling |
| Visualization | Matplotlib + Plotly | Rich charting capabilities |

### API & Integration Layer

| Component | Technology | Rationale |
|-----------|-----------|-----------|
| REST API | FastAPI | High-performance async framework |
| API Documentation | OpenAPI/Swagger | Standard API documentation |
| Rate Limiting | slowapi | API rate limiting |

### Deployment & Infrastructure

| Component | Technology | Rationale |
|-----------|-----------|-----------|
| Environment | Local Development | Personal use scenario |
| Database | SQLite | Lightweight, no setup required |
| Caching | Python Dictionary + File Cache | Simple, sufficient for personal use |
| Logging | Python Logging | Built-in logging framework |

## Implementation Plan

### Phase 1: Foundation (Week 1)
- [ ] Set up project structure and dependencies
- [ ] Implement data models
- [ ] Create SQLite database schema
- [ ] Build basic data collection framework for Taobao and JD

### Phase 2: Core Features (Week 2-3)
- [ ] Implement Taobao product scraping
- [ ] Implement JD.com product scraping
- [ ] Build price range parser
- [ ] Create product specification extraction
- [ ] Build price tracking system

### Phase 3: Analysis Engine (Week 4)
- [ ] Implement feature comparison algorithm
- [ ] Implement price analysis algorithm
- [ ] Create certification verification module
- [ ] Build scenario matching system
- [ ] Develop recommendation engine

### Phase 4: User Interface (Week 5)
- [ ] Build query parser with price range extraction
- [ ] Create result visualizer
- [ ] Implement interactive recommender
- [ ] Design report generator

### Phase 5: Optimization & Testing (Week 6)
- [ ] Implement simple caching strategy (file-based)
- [ ] Optimize performance for personal use
- [ ] Add error handling
- [ ] Create comprehensive tests
- [ ] Test with real Taobao and JD data

### Phase 6: Documentation (Week 7)
- [ ] Write usage documentation
- [ ] Create user guide
- [ ] Document Taobao and JD scraping logic
- [ ] Final testing and bug fixes

## Usage Examples

### Example 1: Portable Clothes Dryer Recommendation

**User Query**: "Recommend a portable clothes dryer under 400 yuan"

**Analysis Process**:
1. Parse price range: 0-400 yuan
2. Extract keywords: portable clothes dryer
3. Search across Taobao and JD.com platforms
4. **Include mainstream major brands**: Midea, Airmate, Supor, Little Bear, Gree, etc.
5. **Use platform discounted prices**: Actual transaction prices after discounts
6. Filter products by price range
7. Multi-dimensional analysis:
   - Product technical specifications comparison (capacity, power, dimensions, weight)
   - Feature difference matrix (common features, unique features, missing features)
   - Price trend analysis
   - Usage scenario matching
   - Brand strength evaluation
8. Generate comprehensive report with purchase links

**Output**:
- Complete analysis report (PDF/HTML/Markdown)
- Product ranking with scores
- Detailed technical specifications comparison
- Feature difference matrix
- Price trend analysis
- Purchase links for JD.com and Taobao
- Recommended product: Midea HBGD08F1 (¥199, score 92.6)

### Example 2: Smartphone Comparison

**User Query**: "Compare iPhone 15 Pro and Samsung Galaxy S24 Ultra for photography"

**Analysis Process**:
1. Extract product specifications (camera, display, processor, etc.)
2. Compare camera systems (megapixels, aperture, sensor size)
3. Analyze pricing and value proposition
4. Check certifications (FCC, CE, etc.)
5. Match to photography use case
6. Generate comparison report with purchase links

**Output**:
- Feature comparison matrix
- Camera performance scores
- Price-to-performance analysis
- Photography-specific recommendations
- Purchase links for both products

### Example 3: Laptop Purchase Recommendation

**User Query**: "Recommend a laptop for video editing under $1500"

**Analysis Process**:
1. Identify user requirements (budget, use case)
2. Search for laptops in price range
3. Filter by video editing requirements (GPU, RAM, storage)
4. Compare specifications and performance
5. Analyze price trends and deals
6. Generate ranked recommendations with purchase links

**Output**:
- Top 3-5 laptop recommendations
- Detailed specification comparison
- Value analysis
- Purchase timing recommendations
- Purchase links for each product

## Quality Assurance

### Testing Strategy

1. **Unit Tests**: Test individual functions and algorithms
2. **Integration Tests**: Test module interactions
3. **End-to-End Tests**: Test complete analysis workflows
4. **Performance Tests**: Verify response time targets
5. **Accuracy Tests**: Validate scoring and recommendation accuracy

### Data Quality Checks

- Cross-verify data from multiple sources
- Validate data freshness
- Check for outliers and anomalies
- Ensure data completeness

### Continuous Improvement

- Collect user feedback
- Monitor recommendation accuracy
- Update benchmark data regularly
- Refine scoring algorithms based on outcomes

## Security & Privacy

- No personal data storage
- Secure API communication (HTTPS)
- Rate limiting to prevent abuse
- Input validation and sanitization
- Regular security audits

## Scalability Considerations

- Horizontal scaling for data collection
- Distributed caching for performance
- Asynchronous processing for long-running tasks
- Database sharding for large datasets
- CDN for static assets

## Monitoring & Maintenance

- Real-time performance monitoring
- Error tracking and alerting
- Automated health checks
- Regular data backup
- Scheduled maintenance windows

---

## Next Steps

This skill is now ready for implementation. When you receive the command "OK，开始实施", the development phase will begin following the implementation plan outlined above.

**Status**: Design Complete ✓
**Awaiting**: Implementation approval from user
