#!/usr/bin/env python
"""
CLI utility to manage Smart Panchayat database
Initialize admin user, seed data, etc.
"""
import sys
from werkzeug.security import generate_password_hash
from app import create_app, db
from app.models import User, Role, Announcement, Job, Poll, PollOption

app = create_app()

def init_admin():
    """Create first admin user"""
    with app.app_context():
        # Check if admin already exists
        admin = User.query.filter_by(username='admin').first()
        if admin:
            print("✓ Admin user already exists (username: admin)")
            return
        
        admin = User(
            username='admin',
            password=generate_password_hash('admin123'),
            full_name='Admin User',
            role=Role.ADMIN,
            village='Headquarters'
        )
        db.session.add(admin)
        db.session.commit()
        print("✓ Admin user created")
        print("  Username: admin")
        print("  Password: admin123")
        print("  ⚠️ Change password after first login!")


def seed_data():
    """Add sample data for testing"""
    with app.app_context():
        # Create sample announcements
        if Announcement.query.count() == 0:
            announcements = [
                Announcement(
                    title='Welcome to Smart Panchayat',
                    content='This is our new digital service portal. Stay tuned for updates!'
                ),
                Announcement(
                    title='Road Maintenance Schedule',
                    content='Scheduled maintenance on Main Road from 15-20 Dec. Please plan accordingly.'
                ),
            ]
            db.session.add_all(announcements)
            db.session.commit()
            print("✓ Sample announcements added")

        # Create sample job
        if Job.query.count() == 0:
            job = Job(
                title='ANGANWADI WORKER',
                description='Positions available for Anganwadi workers. Candidates with education qualification and interest in child development welcome. Apply now!'
            )
            db.session.add(job)
            db.session.commit()
            print("✓ Sample job posted")

        # Create sample poll
        if Poll.query.count() == 0:
            poll = Poll(question='Which service would you like to prioritize?')
            poll.options = [
                PollOption(text='Water Supply'),
                PollOption(text='Road Maintenance'),
                PollOption(text='Health Services'),
                PollOption(text='Education')
            ]
            db.session.add(poll)
            db.session.commit()
            print("✓ Sample poll created")


def reset_db():
    """Clear all tables and reinitialize"""
    with app.app_context():
        db.drop_all()
        db.create_all()
        print("✓ Database reset")


def help():
    """Show help"""
    print("""
Smart Panchayat CLI
Usage: python manage.py [command]

Commands:
  admin     - Create first admin user
  seed      - Add sample announcements, jobs, polls
  reset     - Reset database (deletes all data!)
  help      - Show this help message
  
Example:
  python manage.py admin
  python manage.py seed
    """)


if __name__ == '__main__':
    if len(sys.argv) < 2:
        help()
    else:
        cmd = sys.argv[1].lower()
        if cmd == 'admin':
            init_admin()
        elif cmd == 'seed':
            seed_data()
        elif cmd == 'reset':
            if input("Are you sure? This will delete all data! (yes/no): ").lower() == 'yes':
                reset_db()
        else:
            help()
