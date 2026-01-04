import mysql.connector
from werkzeug.security import generate_password_hash

def create_database():
    # First create the database
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="riyaz123@"
    )
    cursor = conn.cursor()
    
    try:
        cursor.execute("DROP DATABASE IF EXISTS ai_project")
        cursor.execute("CREATE DATABASE ai_project")
        print("Database created successfully!")
    except mysql.connector.Error as err:
        print(f"Error creating database: {err}")
        return False
    finally:
        cursor.close()
        conn.close()

    # Now connect to the database and create tables
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="riyaz123@",
            database="ai_project"
        )
        cursor = conn.cursor()

        # Create users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(100) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL,
                age INT,
                gender VARCHAR(10),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Create health_data table with ALL required columns
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS health_data (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                height DECIMAL(5,2),
                weight DECIMAL(5,2),
                bmi DECIMAL(4,2),
                blood_pressure VARCHAR(20),
                heart_rate INT,
                glucose_level DECIMAL(5,2) DEFAULT 100,
                cholesterol DECIMAL(5,2) DEFAULT 200,
                hdl_cholesterol DECIMAL(5,2) DEFAULT NULL,
                ldl_cholesterol DECIMAL(5,2) DEFAULT NULL,
                triglycerides DECIMAL(5,2) DEFAULT NULL,
                smoking_status INT DEFAULT 0,
                alcohol_consumption INT DEFAULT 0,
                physical_activity_level DECIMAL(4,2) DEFAULT 0,
                sleep_hours DECIMAL(3,1) DEFAULT 8,
                stress_level INT DEFAULT 5,
                diet_type VARCHAR(50) DEFAULT NULL,
                water_intake DECIMAL(3,1) DEFAULT NULL,
                existing_conditions TEXT,
                family_history TEXT,
                medications TEXT,
                allergies TEXT DEFAULT NULL,
                last_checkup DATE DEFAULT NULL,
                improvement_percentage FLOAT DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)

        # Create medical_reports table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS medical_reports (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                report_type VARCHAR(100) DEFAULT 'Medical Report',
                file_name VARCHAR(255) NOT NULL,
                file_path VARCHAR(255),
                analysis_results JSON DEFAULT NULL,
                key_findings JSON DEFAULT NULL,
                doctor_comments TEXT DEFAULT NULL,
                upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)

        # Create health_predictions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS health_predictions (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT,
                prediction_type VARCHAR(50),
                risk_score FLOAT,
                confidence_level FLOAT,
                timeline_prediction TEXT,
                recommendations TEXT,
                prevention_steps TEXT,
                lifestyle_changes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)

        # Create health_timeline table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS health_timeline (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT,
                event_type VARCHAR(50),
                event_description TEXT,
                severity_level INT,
                predicted_date DATE,
                probability FLOAT,
                preventive_actions TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)

        # Create pdf_analysis table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS pdf_analysis (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                file_name VARCHAR(255),
                analysis_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                metrics JSON,
                findings TEXT,
                diagnoses TEXT,
                recommendations TEXT,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)

        # Create analysis_history table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS analysis_history (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                summary TEXT,
                findings TEXT,
                is_new BOOLEAN DEFAULT TRUE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)

        conn.commit()
        print("All tables created successfully!")
        
        # Verify table structure
        cursor.execute("DESCRIBE health_data")
        columns = cursor.fetchall()
        print(f"Health data table has {len(columns)} columns:")
        for col in columns:
            print(f"  - {col[0]}: {col[1]}")
        
        return True

    except mysql.connector.Error as err:
        print(f"Error creating tables: {err}")
        return False
    finally:
        if 'cursor' in locals():
            cursor.close()
        if 'conn' in locals():
            conn.close()

if __name__ == "__main__":
    success = create_database()
    if success:
        print("\nDatabase setup completed successfully!")
        print("You can now run your Flask application.")
    else:
        print("\nDatabase setup failed. Please check the error messages above.")