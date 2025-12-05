# Smart Panchayat Admin Guide

## Overview
The Smart Panchayat Digital Services Portal has a complete admin dashboard for managing village services, complaints, jobs, and announcements. This guide explains how admins use the system.

---

## 1. ADMIN LOGIN

### Credentials
- **Default Username**: `admin`
- **Default Password**: `admin123`

### How to Login
1. Go to http://127.0.0.1:5000 (or your app URL)
2. Click **Login** button in the top-right header
3. Enter credentials and submit
4. You'll be redirected to the **Admin Dashboard**

---

## 2. ADMIN DASHBOARD

### Dashboard Overview
Once logged in, admins see the main dashboard with:
- **Quick Statistics**: Total complaints, jobs, pending tasks
- **Recent Activity**: Latest complaints, job applications
- **Menu Navigation**: Sidebar with admin options

### Dashboard Location
- URL: `/admin/dashboard`
- Accessible from sidebar: **Admin Dashboard ⚙️**

---

## 3. MANAGING COMPLAINTS

### View All Complaints
- **Sidebar Option**: "Manage Complaints 📋"
- **URL**: `/admin/complaints`
- **Features**:
  - List of all citizen complaints
  - Filter by status (Pending, In Progress, Resolved)
  - View complaint details

### Update Complaint Status
1. Click on any complaint in the list
2. You'll see complaint details:
   - Citizen name & contact
   - Issue description
   - Attached media (photos/documents)
   - Current status
3. **Change Status** to:
   - ⏳ **Pending** (New complaint received)
   - ⚙️ **In Progress** (Being handled)
   - ✅ **Resolved** (Complaint addressed)
4. Click **Update Status** to save

### Complaint Details Include
- **Complaint ID**: Unique identifier
- **Citizen Name**: Who filed the complaint
- **Category**: Type of issue (Water, Roads, Health, etc.)
- **Description**: Full complaint text
- **Privacy Level**: Public/Private
- **Attachments**: Media files uploaded by citizen
- **Date Filed**: When complaint was submitted

---

## 4. MANAGING JOB POSTINGS (ROZGAR)

### View All Jobs
- **Sidebar Option**: "Manage Jobs 💼"
- **URL**: `/admin/jobs`
- **Features**:
  - List of all job postings
  - Filter by status (Active, Filled, Closed)
  - View applicants for each job

### Create New Job
1. Click **New Job** button in sidebar
2. **URL**: `/admin/jobs/new`
3. Fill in job details:
   - **Job Title**: Position name (e.g., "Field Worker")
   - **Description**: Job responsibilities & requirements
   - **Department**: Which department (Health, Water, Construction, etc.)
   - **Salary**: Monthly compensation
   - **Eligibility**: Education/experience required
4. Click **Post Job**

### Manage Job Applications
1. Go to **Job Applications** in sidebar
2. **URL**: `/admin/job-applications`
3. See all applications with:
   - Applicant name & contact
   - Applied job position
   - Resume/CV attached
   - Application status
4. **Update Application Status**:
   - ⏳ **Pending** (Review needed)
   - ✅ **Accepted** (Candidate selected)
   - ❌ **Rejected** (Not suitable)
   - 📋 **Shortlisted** (For interview)

### View Applicant Details
- Click on any application
- See full resume/CV
- Contact information for follow-up

---

## 5. ANNOUNCEMENTS & NOTIFICATIONS

### View All Announcements
- **Sidebar Option**: "Announcements 📢"
- **URL**: `/admin/announcements`
- **See**: All announcements posted to the village

### Create New Announcement
1. Click **New Announcement** button
2. **URL**: `/admin/announcements/new`
3. Enter:
   - **Title**: Main headline (e.g., "Water Supply Maintenance")
   - **Content**: Full announcement text
   - **Priority**: Mark as important if needed
4. Click **Publish**
4. Citizens will see this in their announcements feed

### Announcement Examples
- Water supply interruption schedules
- Holiday notifications
- Health camps & vaccination drives
- Government schemes & subsidies
- Construction updates
- Important policy changes

---

## 6. MANAGING POLLS & VOTING

### View Polls
- **Sidebar Option**: "Polls & Voting ✋"
- **URL**: `/admin/polls`
- **See**: All polls and voting results

### Create New Poll
1. Click **New Poll** button
2. **URL**: `/admin/polls/new`
3. Enter:
   - **Question**: Poll topic (e.g., "What's the top village priority?")
   - **Options**: Add multiple choices:
     - Option 1: Water System
     - Option 2: Roads
     - Option 3: Health Centre
     - Option 4: Schools
4. Click **Create Poll**

### View Poll Results
1. Go to **Polls** section
2. Click on any poll to see:
   - **Question** & all options
   - **Vote Count** for each option
   - **Percentage** of votes
   - **Total Voters** participated
3. Charts showing voting trends

### Poll Use Cases
- Ask citizens about priorities (water, roads, schools)
- Community decision-making
- Feedback on government schemes
- Infrastructure improvement voting
- Event/program planning

---

## 7. DOCUMENT MANAGEMENT

### Citizens' Uploaded Documents
- Citizens can upload private documents (land records, certificates, etc.)
- Documents are stored securely in `uploads/user_<id>/`
- Each citizen has their own private folder

### Admin Considerations
- **Respect Privacy**: All citizen documents are private unless marked public
- **Access Control**: Only relevant admins can access specific documents
- **Storage**: Documents backed up regularly

---

## 8. USER MANAGEMENT

### Registered Citizens
- Track all registered users
- Deactivate suspicious accounts if needed
- Monitor system usage

### Admin Roles
- **Super Admin**: Full access to all features
- **Staff Admin**: Limited access (assigned by Super Admin)

---

## 9. WORKFLOW EXAMPLES

### Example 1: Complaint Resolution
1. Citizen submits complaint about broken water pump
2. Admin sees it in **Manage Complaints**
3. Admin updates status to **"In Progress"**
4. Team fixes the pump
5. Admin marks as **"Resolved"**
6. Citizen is notified

### Example 2: Job Posting Process
1. Panchayat needs a health worker
2. Admin posts job in **Manage Jobs**
3. Citizens apply with resumes
4. Admin reviews **Job Applications**
5. Admin shortlists candidates
6. Interviews conducted
7. Admin marks selected candidate as **"Accepted"**

### Example 3: Community Poll
1. Admin creates poll: "What should we build next?"
2. Citizens vote in 3 days
3. Admin reviews results
4. Highest voted option is implemented
5. Admin posts **Announcement** about decision

---

## 10. DASHBOARD COLOR THEME

### Government Branding
- **Header**: Navy blue with saffron accent
- **Sidebar**: Professional menu with emoji icons
- **Color Scheme**: Navy (#0f3554), Saffron (#f39c12)
- **Logo**: Modern SP logo (house + people + leaf)

### Navigation
```
Header (Logo + Title + Language + Auth)
├── Saffron Ribbon (Village Services Message)
├── Left Sidebar (Menu)
│   ├── Dashboard 📊
│   ├── Submit Complaint 📝
│   ├── Rozgar 💼
│   ├── My Documents 📄
│   ├── Announcements 📢
│   ├── Polls ✋
│   └── [ADMIN ONLY]
│       ├── Admin Dashboard ⚙️
│       ├── Manage Complaints 📋
│       ├── Manage Jobs 💼
│       ├── Manage Announcements 📢
│       └── Manage Polls ✋
└── Main Content Area
```

---

## 11. QUICK TIPS FOR ADMINS

✅ **Daily Tasks**
- Check new complaints (morning)
- Update complaint statuses
- Review job applications
- Post important announcements

✅ **Weekly Tasks**
- Review poll results
- Create new polls for community feedback
- Monitor user registrations
- Archive old announcements

✅ **Monthly Tasks**
- Analyze complaint trends
- Post seasonal announcements
- Review job posting effectiveness
- Plan new initiatives

✅ **Best Practices**
- Respond to complaints within 24 hours
- Keep announcements clear & concise
- Use polls for community engagement
- Maintain accurate job descriptions
- Document all actions for transparency

---

## 12. LANGUAGE SUPPORT

### Bilingual Interface
- **English (EN)**: Default language
- **Hindi (हिंदी)**: Full translation support
- Click **EN | हिंदी** toggle in header to switch
- Admin interface supports both languages

---

## 13. TROUBLESHOOTING

### Can't Login?
- Check username/password
- Ensure admin account is created
- Clear browser cache and try again

### Complaint/Job/Announcement Not Showing?
- Refresh the page
- Check if status filters are applied
- Verify database connection

### Need More Admin Accounts?
- Contact system administrator
- New admins created via CLI: `python manage.py admin`

---

## 14. SECURITY NOTES

🔒 **Admin Responsibilities**
- Keep login credentials secure
- Don't share admin account
- Log out when done
- Change password regularly
- Report suspicious activity

---

## Summary

Admins use this portal to:
1. **📋 Manage Complaints** - Track & resolve citizen issues
2. **💼 Post Jobs** - Hire for village positions
3. **📢 Announcements** - Communicate with community
4. **✋ Polls** - Get citizen feedback
5. **📊 Monitor** - Dashboard with statistics
6. **🌐 Bilingual** - Support English & Hindi

The government color theme (navy & saffron) provides a professional, official appearance that builds citizen trust.

---

**Questions?** Contact your system administrator.
