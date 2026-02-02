TEST_SIZE = 0.2
RANDOM_STATE = 42
USER = 'root'
PASSWORD = 'root'
HOST = 'localhost'
PORT = '3306'
DATABASE = 'retainiq'
CONNECTION_STRING = f'mysql+pymysql://{USER}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}'
FOLDER_PATH = r'C:\Users\Admin\Desktop\Projects\RetainIQ Technologies Pvt. Ltd'
TRAIN_FEATURES = [
    'login_inactivity_score',
    'payment_delay_flag',
    'low_usage_flag',
    'support_intensity_score'
]
QUERY = """
    SELECT
    c.customer_id, c.age, c.location, c.subscription_type, c.signup_date,
    MAX(p.last_payment_date) AS last_payment_date,
    AVG(p.payment_delay_days) AS avg_payment_delay, 
    SUM(p.failed_payments_count) AS total_failed_payments,
    u.avg_weekly_usage_hours, u.days_since_last_login, u.courses_completed,
    COUNT(s.ticket_id) AS total_tickets,
    MIN(s.last_ticket_days) AS recent_ticket_days
    
    FROM customers c
    
    LEFT JOIN payments p
        ON c.customer_id = p.customer_id
    LEFT JOIN usage_metrics u
        ON c.customer_id = u.customer_id
    LEFT JOIN support_tickets s
        ON c.customer_id = s.customer_id
    
    GROUP BY
        c.customer_id,
        c.age,
        c.location,
        c.subscription_type,
        c.signup_date,
        u.avg_weekly_usage_hours,
        u.days_since_last_login,
        u.courses_completed
    ;
    """