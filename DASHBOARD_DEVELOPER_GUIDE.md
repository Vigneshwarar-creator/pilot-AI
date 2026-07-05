# Dashboard Quick Reference - Developer Guide

## 📍 File Locations

```
📦 dashboard/
│
├── 📄 models.py              (Empty - ready for future models)
├── 📄 views.py               ✅ Main dashboard view with context
├── 📄 urls.py                ✅ URL routing (path "dashboard/")
├── 📄 admin.py               (Empty)
├── 📄 tests.py               (Empty)
└── 📄 apps.py                (App config)

🎨 templates/dashboard/
│
├── 📄 index.html             ✅ Main dashboard (398 lines)
│    └── Quick stats, progress, charts, activity
│
└── 📁 partials/
    ├── 📄 sidebar.html       ✅ Left sidebar (112 lines)
    ├── 📄 dashboard_header.html  ✅ Welcome header (25 lines)
    └── 📄 dashboard_card.html    ✅ Reusable card (14 lines)

💾 static/
│
├── 📁 css/
│   ├── 📄 dashboard.css      ✅ Dashboard styles (523 lines)
│   ├── 📄 style.css          (Global)
│   └── 📄 profile.css        (Profile module)
│
└── 📁 js/
    ├── 📄 dashboard.js       ✅ Chart.js setup (302 lines)
    └── 📄 main.js            (Global scripts)
```

---

## 🚀 Quick Start

### 1. Access Dashboard
```
URL: http://localhost:8000/dashboard/
Requires: Login + Student Profile
```

### 2. View Source Files
```bash
# Dashboard app
cat dashboard/views.py
cat dashboard/urls.py

# Templates
cat templates/dashboard/index.html
cat templates/dashboard/partials/sidebar.html
cat templates/dashboard/partials/dashboard_header.html
cat templates/dashboard/partials/dashboard_card.html

# Styling
cat static/css/dashboard.css

# JavaScript
cat static/js/dashboard.js
```

---

## 🔧 Common Tasks

### Update Dummy Data

**File**: `dashboard/views.py` (Lines 15-90)

```python
# Update tasks
today_tasks = {
    "total": 10,              # ← Change here
    "completed": 7,
    "remaining": 3,
}

# Update streak
current_streak = {
    "daily": 20,              # ← Change here
    "weekly": 8,
    "best_streak": 40,
}

# Update notifications (lines 50-90)
recent_notifications = [
    {
        "id": 1,
        "title": "Your Title",  # ← Customize
        "message": "Your message",
        "type": "success",  # success/info/warning/danger
        "time": "2 hours ago",
    },
]
```

### Add New Sidebar Item

**File**: `templates/dashboard/partials/sidebar.html` (Line 40+)

```html
<!-- Add before closing </div> -->
<a href="{% url 'module:view' %}" 
   class="sidebar-link" 
   title="Module Name">
    <i class="fa-solid fa-icon-name"></i>
    <span>Module Name</span>
</a>
```

### Add New Dashboard Card

**File**: `templates/dashboard/index.html` (After line 200)

```html
<div class="col-md-6 col-lg-3">
    <div class="dashboard-card">
        <div class="card-header">
            <i class="fa-solid fa-icon text-primary me-2"></i>
            <span class="fw-bold">Card Title</span>
        </div>
        <div class="card-body">
            <!-- Content -->
        </div>
    </div>
</div>
```

### Add New Chart

**File**: `dashboard/views.py` - Add to `chart_data`:

```python
chart_data = {
    "new_chart": {
        "labels": ["Label1", "Label2", ...],
        "data": [10, 20, ...],
    },
}
```

**File**: `templates/dashboard/index.html` - Add canvas:

```html
<div class="dashboard-card">
    <div class="card-body">
        <canvas id="chart-new"></canvas>
    </div>
</div>
```

**File**: `static/js/dashboard.js` - Add function:

```javascript
function initNewChart() {
    const ctx = document.getElementById('chart-new');
    if (!ctx) return;

    new Chart(ctx, {
        type: 'bar',  // or 'line', 'radar', etc.
        data: {
            labels: chartData.new_chart.labels,
            datasets: [{
                label: 'Dataset Label',
                data: chartData.new_chart.data,
                backgroundColor: chartColors.primary,
            }],
        },
        options: defaultChartOptions,
    });
}
```

Then call in `initializeDashboardCharts()`:

```javascript
function initializeDashboardCharts() {
    if (typeof Chart === 'undefined') {
        console.error('Chart.js not loaded');
        return;
    }
    
    initWeeklyHoursChart();
    initSkillGrowthChart();
    initAssessmentScoresChart();
    initNewChart();  // ← Add here
}
```

### Change Color Theme

**File**: `static/css/dashboard.css`

```css
/* Lines 1-20 */
/* Update primary color */
.sidebar-link:hover {
    color: #YOUR-COLOR;  /* ← Change here */
}

/* Update progress bar */
.progress-bar {
    background: linear-gradient(90deg, #YOUR-COLOR, #DARKER-COLOR);
}

/* Update button colors */
.btn-outline-primary {
    color: #YOUR-COLOR;  /* ← Change here */
    border-color: #YOUR-COLOR;
}
```

**File**: `static/js/dashboard.js`

```javascript
const chartColors = {
    primary: '#YOUR-COLOR',      # ← Change here
    success: '#28a745',
    warning: '#ffc107',
    danger: '#dc3545',
    info: '#17a2b8',
    light: '#YOUR-LIGHT-COLOR',  # ← Change here
};
```

### Customize Layout

**File**: `templates/dashboard/index.html`

```html
<!-- Adjust responsive columns -->
<div class="col-md-6 col-lg-3">  ← Desktop: 4 cols, Tablet: 2 cols
    <!-- Content -->
</div>

<!-- Change sidebar width -->
<!-- Edit styles in dashboard.css -->
.sidebar-nav {
    width: 300px;  ← Change from 250px
}

.main-content {
    margin-left: 300px;  ← Update accordingly
}
```

---

## 📊 Context Variables Reference

**Available in `dashboard/index.html`**:

```python
# Student Info
student_name       # User's full name
dream_role         # Career goal
current_year       # Academic year

# Progress
profile_completion # Profile completion %

# Task Data
today_tasks = {
    "total": 8,
    "completed": 5,
    "remaining": 3,
}

# Streaks
current_streak = {
    "daily": 12,
    "weekly": 6,
    "best_streak": 28,
}

# Skills
skill_progress = {
    "python": 75,
    "dsa": 60,
    "system_design": 45,
}

# Placement
placement_readiness = {
    "score": 68,
    "level": "Good",
}

# Progress Sections
progress_sections = {
    "profile": 95,
    "roadmap": 42,
    "assessment": 35,
    "coding": 58,
    "overall": 57,
}

# Lists
recent_notifications  # 5 items
recent_activity       # 5 items
quick_actions         # 5 buttons
chart_data           # 3 chart datasets
```

---

## 🎨 CSS Classes Reference

```css
/* Layout */
.sidebar-nav          /* Left sidebar */
.main-content         /* Main area */
.dashboard-top-bar    /* Sticky header */

/* Cards */
.dashboard-card       /* Card container */
.card-header          /* Card title area */
.card-body            /* Card content */

/* Navigation */
.sidebar-link         /* Nav link */
.sidebar-link.active  /* Active link */

/* Progress */
.progress             /* Progress bar container */
.progress-bar         /* Colored bar */

/* Buttons */
.btn-outline-primary  /* Primary button */
.btn-outline-info     /* Info button */
.btn-outline-success  /* Success button */
.btn-outline-warning  /* Warning button */

/* Lists */
.list-group           /* List container */
.list-group-item      /* List item */

/* Activity */
.activity-icon        /* Activity indicator */

/* Responsive */
@media (max-width: 768px)   /* Mobile */
@media (max-width: 992px)   /* Tablet */
```

---

## 🔗 URL Patterns

**File**: `dashboard/urls.py`

```python
urlpatterns = [
    path("", views.dashboard_index, name="index"),
    # Available as: {% url 'dashboard:index' %}
]
```

---

## 📱 Responsive Classes

```html
<!-- Responsive columns -->
<div class="col-md-6 col-lg-3">
    <!-- 
    Mobile: 100% width
    Tablet (md): 50%
    Desktop (lg): 25%
    -->
</div>

<!-- Responsive grid spacing -->
<div class="row g-3">  <!-- Responsive gap -->
    <!-- Spacing: 3 on desktop, 2 on tablet, 1 on mobile -->
</div>

<!-- Responsive text -->
<h2 class="fw-bold">
    <!-- Font size adjusts automatically -->
</h2>
```

---

## 🐛 Debugging

### Check Console Errors
```bash
# Browser DevTools (F12)
Console tab → Check for JavaScript errors
Network tab → Check for failed requests
```

### Check Template Rendering
```django
<!-- Add debug output -->
{{ student_name|default:"Name not found" }}
{{ progress_sections.profile|default:"0" }}%
```

### Check Chart Initialization
```javascript
// Add to browser console
console.log(chartData);        // Check data
console.log(Chart);            // Check Chart.js loaded
Chart.helpers.each(Chart.instances, i => console.log(i));  // Active charts
```

### Common Issues & Fixes

| Issue | Cause | Fix |
|-------|-------|-----|
| Charts not showing | Chart.js not loaded | Check CDN link in base.html |
| Sidebar missing | CSS not loaded | Clear cache (Ctrl+Shift+R) |
| Data undefined | Context not passed | Check dashboard_index() view |
| Colors wrong | CSS override | Check CSS specificity |
| Mobile broken | Bootstrap missing | Verify bootstrap.min.css loaded |

---

## 📈 Performance Tips

1. **CSS**: Minimize, use vendor prefixes
2. **JS**: Defer non-critical scripts
3. **Images**: Optimize & compress
4. **Charts**: Lazy load off-screen charts
5. **Cache**: Use static file caching

---

## 🔄 Update Workflow

```
1. Make changes locally
   ↓
2. Test in browser (F12 DevTools)
   ↓
3. Check console for errors
   ↓
4. Test responsive (Device Toolbar)
   ↓
5. Verify all charts render
   ↓
6. Test sidebar navigation
   ↓
7. Commit changes
```

---

## 📚 Resources

- **Bootstrap 5 Docs**: https://getbootstrap.com/docs/5.0/
- **Chart.js Docs**: https://www.chartjs.org/docs/latest/
- **Font Awesome Icons**: https://fontawesome.com/icons
- **Django Templates**: https://docs.djangoproject.com/en/stable/topics/templates/

---

## ✅ Checklist

- [ ] Dashboard loads without errors
- [ ] All 4 quick stats cards display
- [ ] All 5 quick action buttons work
- [ ] All 3 charts render
- [ ] Sidebar navigation links active
- [ ] Responsive on mobile (< 768px)
- [ ] Responsive on tablet (768-992px)
- [ ] Colors match theme
- [ ] No console errors
- [ ] Charts use correct data

---

**Last Updated**: July 5, 2026  
**Status**: ✅ Production Ready

