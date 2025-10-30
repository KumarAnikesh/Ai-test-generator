"""
Test History Module
Stores and retrieves test execution history using SQLite
"""

import sqlite3
import json
import os
from datetime import datetime
from typing import List, Dict, Optional


class TestHistoryManager:
    def __init__(self, db_path: str = None):
        """
        Initialize the test history manager

        Args:
            db_path: Path to SQLite database file
        """
        if db_path is None:
            db_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
            if not os.path.exists(db_dir):
                os.makedirs(db_dir)
            db_path = os.path.join(db_dir, "test_history.db")

        self.db_path = db_path
        self._create_tables()

    def _create_tables(self):
        """Create database tables if they don't exist"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Test runs table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS test_runs (
                run_id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT NOT NULL,
                model_name TEXT,
                total_tests INTEGER,
                passed INTEGER,
                failed INTEGER,
                success_rate REAL,
                execution_time REAL,
                timestamp TEXT NOT NULL
            )
        ''')

        # Individual test results table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS test_results (
                result_id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_id INTEGER,
                test_id TEXT,
                test_name TEXT,
                test_type TEXT,
                status TEXT,
                execution_time REAL,
                error_message TEXT,
                screenshot TEXT,
                timestamp TEXT,
                FOREIGN KEY (run_id) REFERENCES test_runs (run_id)
            )
        ''')

        conn.commit()
        conn.close()

    def save_test_run(self, url: str, test_cases: List[Dict], test_results: List[Dict],
                      summary: Dict, model_name: str = "llama2") -> int:
        """
        Save a complete test run to the database

        Args:
            url: Website URL tested
            test_cases: List of test case dictionaries
            test_results: List of test result dictionaries
            summary: Test summary dictionary
            model_name: AI model used

        Returns:
            run_id: ID of the saved test run
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Insert test run
        cursor.execute('''
            INSERT INTO test_runs (url, model_name, total_tests, passed, failed,
                                 success_rate, execution_time, timestamp)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            url,
            model_name,
            summary.get('total_tests', 0),
            summary.get('passed', 0),
            summary.get('failed', 0),
            summary.get('success_rate', 0),
            summary.get('total_execution_time', 0),
            datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        ))

        run_id = cursor.lastrowid

        # Insert individual test results
        for result in test_results:
            cursor.execute('''
                INSERT INTO test_results (run_id, test_id, test_name, test_type, status,
                                        execution_time, error_message, screenshot, timestamp)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                run_id,
                result.get('test_id', ''),
                result.get('test_name', ''),
                result.get('test_type', ''),
                result.get('status', 'FAIL'),
                result.get('execution_time', 0),
                result.get('error_message', ''),
                result.get('screenshot', ''),
                result.get('timestamp', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
            ))

        conn.commit()
        conn.close()

        return run_id

    def get_test_runs(self, url: str = None, limit: int = 10) -> List[Dict]:
        """
        Get test run history

        Args:
            url: Optional URL filter
            limit: Maximum number of runs to return

        Returns:
            List of test run dictionaries
        """
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        if url:
            cursor.execute('''
                SELECT * FROM test_runs
                WHERE url = ?
                ORDER BY timestamp DESC
                LIMIT ?
            ''', (url, limit))
        else:
            cursor.execute('''
                SELECT * FROM test_runs
                ORDER BY timestamp DESC
                LIMIT ?
            ''', (limit,))

        rows = cursor.fetchall()
        conn.close()

        return [dict(row) for row in rows]

    def get_test_results(self, run_id: int) -> List[Dict]:
        """
        Get test results for a specific run

        Args:
            run_id: Test run ID

        Returns:
            List of test result dictionaries
        """
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        cursor.execute('''
            SELECT * FROM test_results
            WHERE run_id = ?
            ORDER BY result_id
        ''', (run_id,))

        rows = cursor.fetchall()
        conn.close()

        return [dict(row) for row in rows]

    def get_analytics(self, url: str = None, days: int = 30) -> Dict:
        """
        Get analytics data for test runs

        Args:
            url: Optional URL filter
            days: Number of days to analyze

        Returns:
            Analytics dictionary with trends and statistics
        """
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        # Get runs from the last N days
        if url:
            cursor.execute('''
                SELECT * FROM test_runs
                WHERE url = ?
                AND date(timestamp) >= date('now', '-' || ? || ' days')
                ORDER BY timestamp ASC
            ''', (url, days))
        else:
            cursor.execute('''
                SELECT * FROM test_runs
                WHERE date(timestamp) >= date('now', '-' || ? || ' days')
                ORDER BY timestamp ASC
            ''', (days,))

        rows = cursor.fetchall()
        runs = [dict(row) for row in rows]
        conn.close()

        if not runs:
            return {
                'total_runs': 0,
                'average_success_rate': 0,
                'trend': 'stable',
                'best_run': None,
                'worst_run': None,
                'history': []
            }

        # Calculate analytics
        total_runs = len(runs)
        avg_success_rate = sum(r['success_rate'] for r in runs) / total_runs
        best_run = max(runs, key=lambda x: x['success_rate'])
        worst_run = min(runs, key=lambda x: x['success_rate'])

        # Determine trend
        if total_runs >= 2:
            recent_avg = sum(r['success_rate'] for r in runs[-3:]) / min(3, total_runs)
            older_avg = sum(r['success_rate'] for r in runs[:3]) / min(3, total_runs)

            if recent_avg > older_avg + 5:
                trend = 'improving'
            elif recent_avg < older_avg - 5:
                trend = 'declining'
            else:
                trend = 'stable'
        else:
            trend = 'insufficient_data'

        # Prepare history for charting
        history = [
            {
                'timestamp': r['timestamp'],
                'success_rate': r['success_rate'],
                'passed': r['passed'],
                'failed': r['failed'],
                'total': r['total_tests']
            }
            for r in runs
        ]

        return {
            'total_runs': total_runs,
            'average_success_rate': round(avg_success_rate, 2),
            'trend': trend,
            'best_run': {
                'run_id': best_run['run_id'],
                'timestamp': best_run['timestamp'],
                'success_rate': best_run['success_rate']
            },
            'worst_run': {
                'run_id': worst_run['run_id'],
                'timestamp': worst_run['timestamp'],
                'success_rate': worst_run['success_rate']
            },
            'history': history
        }

    def clear_old_data(self, days: int = 90):
        """
        Clear test data older than specified days

        Args:
            days: Number of days to keep
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            DELETE FROM test_results
            WHERE run_id IN (
                SELECT run_id FROM test_runs
                WHERE date(timestamp) < date('now', '-' || ? || ' days')
            )
        ''', (days,))

        cursor.execute('''
            DELETE FROM test_runs
            WHERE date(timestamp) < date('now', '-' || ? || ' days')
        ''', (days,))

        conn.commit()
        deleted_count = cursor.rowcount
        conn.close()

        return deleted_count
