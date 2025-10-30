"""
HTML Report Generator Module
Generates interactive HTML reports for test results
"""

import os
from datetime import datetime
from typing import List, Dict, Optional


class HTMLReportGenerator:
    def __init__(self, output_dir: str = None):
        """
        Initialize HTML report generator

        Args:
            output_dir: Directory to save HTML reports
        """
        if output_dir is None:
            output_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "reports")

        self.output_dir = output_dir
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

    def generate_test_report(self, url: str, test_cases: List[Dict], test_results: List[Dict],
                            summary: Dict, analytics: Dict = None) -> str:
        """
        Generate interactive HTML report

        Args:
            url: Website URL tested
            test_cases: List of test cases
            test_results: List of test results
            summary: Test summary dictionary
            analytics: Optional analytics data

        Returns:
            Path to generated HTML file
        """
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"test_report_{timestamp}.html"
        filepath = os.path.join(self.output_dir, filename)

        html_content = self._generate_html(url, test_cases, test_results, summary, analytics)

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html_content)

        return filepath

    def _generate_html(self, url: str, test_cases: List[Dict], test_results: List[Dict],
                       summary: Dict, analytics: Dict = None) -> str:
        """Generate HTML content"""

        # Generate test results rows
        results_html = ""
        for idx, result in enumerate(test_results, 1):
            status = result.get('status', 'FAIL')
            status_class = 'status-pass' if status == 'PASS' else 'status-fail'
            status_icon = '✓' if status == 'PASS' else '✗'

            screenshot = result.get('screenshot', '')
            screenshot_html = ""
            if screenshot and os.path.exists(screenshot):
                screenshot_name = os.path.basename(screenshot)
                screenshot_html = f'''
                    <a href="file://{screenshot}" target="_blank" class="screenshot-link">
                        📸 View Screenshot
                    </a>
                '''

            error_msg = result.get('error_message', '')
            error_html = f'<div class="error-message">Error: {error_msg}</div>' if error_msg else ''

            results_html += f'''
                <tr class="{status_class}">
                    <td>{idx}</td>
                    <td>{result.get('test_id', 'N/A')}</td>
                    <td>{result.get('test_name', 'Unknown')}</td>
                    <td>{result.get('test_type', 'functional')}</td>
                    <td><span class="status-badge {status_class}">{status_icon} {status}</span></td>
                    <td>{result.get('execution_time', 0)}s</td>
                    <td>
                        {screenshot_html}
                        {error_html}
                    </td>
                </tr>
            '''

        # Generate analytics section
        analytics_html = ""
        if analytics and analytics.get('total_runs', 0) > 0:
            trend = analytics.get('trend', 'stable')
            trend_icon = {
                'improving': '📈',
                'declining': '📉',
                'stable': '➡️',
                'insufficient_data': '❓'
            }.get(trend, '➡️')

            # Show helpful message for insufficient data
            trend_message = ""
            if trend == 'insufficient_data':
                trend_message = '<div class="info-message">💡 Run more tests to see trend analysis (minimum 2 runs required)</div>'

            analytics_html = f'''
                <div class="analytics-section">
                    <h2>📊 Analytics & Trends</h2>
                    <div class="analytics-grid">
                        <div class="analytics-card">
                            <div class="analytics-label">Total Runs</div>
                            <div class="analytics-value">{analytics.get('total_runs', 0)}</div>
                        </div>
                        <div class="analytics-card">
                            <div class="analytics-label">Avg Success Rate</div>
                            <div class="analytics-value">{analytics.get('average_success_rate', 0)}%</div>
                        </div>
                        <div class="analytics-card">
                            <div class="analytics-label">Trend</div>
                            <div class="analytics-value">{trend_icon} {trend.replace('_', ' ').title()}</div>
                        </div>
                    </div>
                    {trend_message}

                    <div class="trend-chart">
                        <h3>Success Rate History</h3>
                        <div class="chart-container">
                            <canvas id="trendChart"></canvas>
                        </div>
                    </div>
                </div>
            '''

        # Generate chart data
        chart_data = []
        chart_labels = []
        if analytics and analytics.get('history'):
            for h in analytics['history'][-10:]:  # Last 10 runs
                chart_labels.append(h['timestamp'])
                chart_data.append(h['success_rate'])

        html = f'''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Test Report - {url}</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js"></script>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            min-height: 100vh;
        }}

        .container {{
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
            overflow: hidden;
        }}

        .header {{
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }}

        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
        }}

        .header .url {{
            color: #00d4ff;
            font-size: 1.2em;
        }}

        .timestamp {{
            color: #94a3b8;
            margin-top: 10px;
        }}

        .summary {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            padding: 40px;
            background: #f8fafc;
        }}

        .summary-card {{
            background: white;
            padding: 25px;
            border-radius: 15px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            text-align: center;
            transition: all 0.3s;
            cursor: pointer;
            position: relative;
        }}

        .summary-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 8px 12px rgba(0, 0, 0, 0.15);
        }}

        .summary-card.clickable::after {{
            content: '👆 Click to view';
            position: absolute;
            bottom: 5px;
            left: 50%;
            transform: translateX(-50%);
            font-size: 0.7em;
            color: #94a3b8;
            opacity: 0;
            transition: opacity 0.3s;
        }}

        .summary-card.clickable:hover::after {{
            opacity: 1;
        }}

        .summary-card .label {{
            color: #64748b;
            font-size: 0.9em;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 10px;
        }}

        .summary-card .value {{
            font-size: 2.5em;
            font-weight: bold;
            color: #1a1a2e;
        }}

        .summary-card.passed .value {{
            color: #00ff88;
        }}

        .summary-card.failed .value {{
            color: #ff2e63;
        }}

        .summary-card.rate .value {{
            color: #00d4ff;
        }}

        .results-section {{
            padding: 40px;
        }}

        .results-section h2 {{
            color: #1a1a2e;
            margin-bottom: 20px;
            font-size: 2em;
        }}

        .filter-buttons {{
            margin-bottom: 20px;
        }}

        .filter-btn {{
            padding: 10px 20px;
            margin-right: 10px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-weight: bold;
            transition: all 0.3s;
        }}

        .filter-btn.active {{
            transform: scale(1.05);
        }}

        .filter-btn.all {{
            background: #64748b;
            color: white;
        }}

        .filter-btn.passed {{
            background: #00ff88;
            color: #000;
        }}

        .filter-btn.failed {{
            background: #ff2e63;
            color: white;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            background: white;
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }}

        thead {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }}

        th {{
            padding: 15px;
            text-align: left;
            font-weight: 600;
        }}

        td {{
            padding: 15px;
            border-bottom: 1px solid #e2e8f0;
        }}

        tr:hover {{
            background: #f1f5f9;
        }}

        .status-badge {{
            padding: 5px 15px;
            border-radius: 20px;
            font-weight: bold;
            display: inline-block;
        }}

        .status-pass {{
            background: #d1fae5;
            color: #065f46;
        }}

        .status-fail {{
            background: #fee2e2;
            color: #991b1b;
        }}

        .screenshot-link {{
            display: inline-block;
            color: #667eea;
            text-decoration: none;
            padding: 5px 10px;
            border-radius: 5px;
            background: #e0e7ff;
            transition: all 0.3s;
        }}

        .screenshot-link:hover {{
            background: #667eea;
            color: white;
        }}

        .error-message {{
            color: #dc2626;
            font-size: 0.9em;
            margin-top: 5px;
            padding: 5px;
            background: #fee2e2;
            border-radius: 5px;
        }}

        .analytics-section {{
            padding: 40px;
            background: #f8fafc;
        }}

        .analytics-section h2 {{
            color: #1a1a2e;
            margin-bottom: 20px;
        }}

        .analytics-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}

        .analytics-card {{
            background: white;
            padding: 20px;
            border-radius: 15px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            text-align: center;
        }}

        .analytics-label {{
            color: #64748b;
            font-size: 0.9em;
            margin-bottom: 10px;
        }}

        .analytics-value {{
            font-size: 2em;
            font-weight: bold;
            color: #667eea;
        }}

        .trend-chart {{
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }}

        .trend-chart h3 {{
            margin-bottom: 20px;
            color: #1a1a2e;
        }}

        .chart-container {{
            position: relative;
            height: 300px;
        }}

        .info-message {{
            background: #e0f2fe;
            color: #075985;
            padding: 15px;
            border-radius: 10px;
            margin: 20px 0;
            border-left: 4px solid #0284c7;
        }}

        /* Modal styles */
        .modal {{
            display: none;
            position: fixed;
            z-index: 1000;
            left: 0;
            top: 0;
            width: 100%;
            height: 100%;
            overflow: auto;
            background-color: rgba(0, 0, 0, 0.7);
            animation: fadeIn 0.3s;
        }}

        @keyframes fadeIn {{
            from {{ opacity: 0; }}
            to {{ opacity: 1; }}
        }}

        .modal-content {{
            background-color: white;
            margin: 5% auto;
            padding: 30px;
            border-radius: 20px;
            width: 80%;
            max-width: 800px;
            max-height: 80vh;
            overflow-y: auto;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
            animation: slideDown 0.3s;
        }}

        @keyframes slideDown {{
            from {{
                transform: translateY(-50px);
                opacity: 0;
            }}
            to {{
                transform: translateY(0);
                opacity: 1;
            }}
        }}

        .modal-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
            padding-bottom: 15px;
            border-bottom: 2px solid #e2e8f0;
        }}

        .modal-header h2 {{
            color: #1a1a2e;
            margin: 0;
        }}

        .close {{
            color: #94a3b8;
            font-size: 35px;
            font-weight: bold;
            cursor: pointer;
            transition: color 0.3s;
        }}

        .close:hover {{
            color: #1a1a2e;
        }}

        .test-detail-card {{
            background: #f8fafc;
            padding: 15px;
            border-radius: 10px;
            margin-bottom: 15px;
            border-left: 4px solid #667eea;
        }}

        .test-detail-card h3 {{
            color: #1a1a2e;
            margin-bottom: 10px;
            font-size: 1.1em;
        }}

        .test-detail-card p {{
            margin: 5px 0;
            color: #475569;
        }}

        .test-detail-card .test-steps {{
            background: white;
            padding: 10px;
            border-radius: 5px;
            margin-top: 10px;
        }}

        .footer {{
            text-align: center;
            padding: 30px;
            color: #64748b;
            background: #1a1a2e;
            color: white;
        }}

        @media print {{
            body {{
                background: white;
            }}

            .container {{
                box-shadow: none;
            }}

            .filter-buttons {{
                display: none;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🧪 Test Execution Report</h1>
            <div class="url">{url}</div>
            <div class="timestamp">Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</div>
        </div>

        <div class="summary">
            <div class="summary-card clickable" onclick="showAllTests()">
                <div class="label">Total Tests</div>
                <div class="value">{summary.get('total_tests', 0)}</div>
            </div>
            <div class="summary-card passed clickable" onclick="showPassedTests()">
                <div class="label">Passed</div>
                <div class="value">{summary.get('passed', 0)}</div>
            </div>
            <div class="summary-card failed clickable" onclick="showFailedTests()">
                <div class="label">Failed</div>
                <div class="value">{summary.get('failed', 0)}</div>
            </div>
            <div class="summary-card rate clickable" onclick="showSuccessRateInfo()">
                <div class="label">Success Rate</div>
                <div class="value">{summary.get('success_rate', 0)}%</div>
            </div>
            <div class="summary-card clickable" onclick="showExecutionTimeInfo()">
                <div class="label">Execution Time</div>
                <div class="value">{summary.get('total_execution_time', 0)}s</div>
            </div>
        </div>

        {analytics_html}

        <div class="results-section">
            <h2>📋 Test Results</h2>

            <div class="filter-buttons">
                <button class="filter-btn all active" onclick="filterResults('all')">All Tests</button>
                <button class="filter-btn passed" onclick="filterResults('PASS')">Passed Only</button>
                <button class="filter-btn failed" onclick="filterResults('FAIL')">Failed Only</button>
            </div>

            <table id="resultsTable">
                <thead>
                    <tr>
                        <th>#</th>
                        <th>Test ID</th>
                        <th>Test Name</th>
                        <th>Type</th>
                        <th>Status</th>
                        <th>Time</th>
                        <th>Details</th>
                    </tr>
                </thead>
                <tbody>
                    {results_html}
                </tbody>
            </table>
        </div>

        <div class="footer">
            <p>🤖 Generated by AI-Based Automated Test Generator</p>
            <p>Powered by Ollama AI</p>
        </div>
    </div>

    <!-- Modals -->
    <div id="testDetailsModal" class="modal">
        <div class="modal-content">
            <div class="modal-header">
                <h2 id="modalTitle">Test Details</h2>
                <span class="close" onclick="closeModal()">&times;</span>
            </div>
            <div id="modalBody"></div>
        </div>
    </div>

    <script>
        // Test results data for JavaScript
        const testResults = {self._generate_test_data_json(test_results)};
        const testCases = {self._generate_test_cases_json(test_cases)};
    </script>

    <script>
        // Filter functionality
        function filterResults(status) {{
            const rows = document.querySelectorAll('#resultsTable tbody tr');
            const buttons = document.querySelectorAll('.filter-btn');

            buttons.forEach(btn => btn.classList.remove('active'));
            event.target.classList.add('active');

            rows.forEach(row => {{
                if (status === 'all') {{
                    row.style.display = '';
                }} else {{
                    const rowStatus = row.querySelector('.status-badge').textContent.includes(status);
                    row.style.display = rowStatus ? '' : 'none';
                }}
            }});
        }}

        // Chart generation
        const chartData = {chart_data};
        const chartLabels = {chart_labels};

        if (chartData.length > 0) {{
            const ctx = document.getElementById('trendChart');
            if (ctx) {{
                new Chart(ctx, {{
                    type: 'line',
                    data: {{
                        labels: chartLabels.map(l => l.split(' ')[0]),
                        datasets: [{{
                            label: 'Success Rate (%)',
                            data: chartData,
                            borderColor: '#667eea',
                            backgroundColor: 'rgba(102, 126, 234, 0.1)',
                            tension: 0.4,
                            fill: true,
                            pointRadius: 5,
                            pointHoverRadius: 7
                        }}]
                    }},
                    options: {{
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: {{
                            legend: {{
                                display: true,
                                position: 'top'
                            }},
                            tooltip: {{
                                mode: 'index',
                                intersect: false
                            }}
                        }},
                        scales: {{
                            y: {{
                                beginAtZero: true,
                                max: 100,
                                ticks: {{
                                    callback: function(value) {{
                                        return value + '%';
                                    }}
                                }}
                            }}
                        }}
                    }}
                }});
            }}
        }}

        // Modal functions
        function closeModal() {{
            document.getElementById('testDetailsModal').style.display = 'none';
        }}

        function showModal(title, content) {{
            document.getElementById('modalTitle').textContent = title;
            document.getElementById('modalBody').innerHTML = content;
            document.getElementById('testDetailsModal').style.display = 'block';
        }}

        // Click outside modal to close
        window.onclick = function(event) {{
            const modal = document.getElementById('testDetailsModal');
            if (event.target == modal) {{
                closeModal();
            }}
        }}

        // Show all tests
        function showAllTests() {{
            let content = '<h3>All Test Cases</h3>';
            testResults.forEach((test, idx) => {{
                const statusClass = test.status === 'PASS' ? 'status-pass' : 'status-fail';
                const statusIcon = test.status === 'PASS' ? '✓' : '✗';
                content += `
                    <div class="test-detail-card">
                        <h3>${{idx + 1}}. ${{test.test_name || 'Unknown Test'}}</h3>
                        <p><strong>Test ID:</strong> ${{test.test_id || 'N/A'}}</p>
                        <p><strong>Type:</strong> ${{test.test_type || 'functional'}}</p>
                        <p><strong>Status:</strong> <span class="status-badge ${{statusClass}}">${{statusIcon}} ${{test.status}}</span></p>
                        <p><strong>Execution Time:</strong> ${{test.execution_time || 0}}s</p>
                        ${{test.error_message ? '<div class="error-message">Error: ' + test.error_message + '</div>' : ''}}
                    </div>
                `;
            }});
            showModal('All Tests', content);
            filterResults('all');
            scrollToResults();
        }}

        // Show passed tests
        function showPassedTests() {{
            const passedTests = testResults.filter(t => t.status === 'PASS');
            let content = '<h3>Passed Tests</h3>';
            if (passedTests.length === 0) {{
                content += '<p>No passed tests found.</p>';
            }} else {{
                passedTests.forEach((test, idx) => {{
                    content += `
                        <div class="test-detail-card">
                            <h3>${{idx + 1}}. ${{test.test_name || 'Unknown Test'}}</h3>
                            <p><strong>Test ID:</strong> ${{test.test_id || 'N/A'}}</p>
                            <p><strong>Type:</strong> ${{test.test_type || 'functional'}}</p>
                            <p><strong>Execution Time:</strong> ${{test.execution_time || 0}}s</p>
                        </div>
                    `;
                }});
            }}
            showModal('Passed Tests', content);
            filterResults('PASS');
            scrollToResults();
        }}

        // Show failed tests
        function showFailedTests() {{
            const failedTests = testResults.filter(t => t.status === 'FAIL');
            let content = '<h3>Failed Tests</h3>';
            if (failedTests.length === 0) {{
                content += '<p>No failed tests found. Great job! 🎉</p>';
            }} else {{
                failedTests.forEach((test, idx) => {{
                    content += `
                        <div class="test-detail-card">
                            <h3>${{idx + 1}}. ${{test.test_name || 'Unknown Test'}}</h3>
                            <p><strong>Test ID:</strong> ${{test.test_id || 'N/A'}}</p>
                            <p><strong>Type:</strong> ${{test.test_type || 'functional'}}</p>
                            <p><strong>Execution Time:</strong> ${{test.execution_time || 0}}s</p>
                            ${{test.error_message ? '<div class="error-message">Error: ' + test.error_message + '</div>' : ''}}
                        </div>
                    `;
                }});
            }}
            showModal('Failed Tests', content);
            filterResults('FAIL');
            scrollToResults();
        }}

        // Show success rate info
        function showSuccessRateInfo() {{
            const total = testResults.length;
            const passed = testResults.filter(t => t.status === 'PASS').length;
            const failed = testResults.filter(t => t.status === 'FAIL').length;
            const rate = total > 0 ? ((passed / total) * 100).toFixed(2) : 0;

            let content = `
                <h3>Success Rate Analysis</h3>
                <div style="background: #f8fafc; padding: 20px; border-radius: 10px; margin: 15px 0;">
                    <h4 style="color: #1a1a2e; margin-bottom: 15px;">Statistics:</h4>
                    <p style="font-size: 1.1em;"><strong>Total Tests:</strong> ${{total}}</p>
                    <p style="font-size: 1.1em; color: #00ff88;"><strong>Passed:</strong> ${{passed}} (${{((passed/total)*100).toFixed(1)}}%)</p>
                    <p style="font-size: 1.1em; color: #ff2e63;"><strong>Failed:</strong> ${{failed}} (${{((failed/total)*100).toFixed(1)}}%)</p>
                    <p style="font-size: 1.3em; margin-top: 15px;"><strong>Success Rate:</strong> <span style="color: #00d4ff;">${{rate}}%</span></p>
                </div>
                <div style="background: #e0f2fe; padding: 15px; border-radius: 10px; border-left: 4px solid #0284c7;">
                    <p style="color: #075985;">
                        ${{rate >= 80 ? '🎉 Excellent! Your tests are performing very well.' :
                          rate >= 60 ? '✓ Good performance, but there is room for improvement.' :
                          '⚠️ Low success rate. Consider reviewing failed tests.'}}
                    </p>
                </div>
            `;
            showModal('Success Rate Details', content);
        }}

        // Show execution time info
        function showExecutionTimeInfo() {{
            const times = testResults.map(t => ({{
                name: t.test_name,
                time: t.execution_time || 0
            }}));
            times.sort((a, b) => b.time - a.time);

            const totalTime = times.reduce((sum, t) => sum + t.time, 0);
            const avgTime = totalTime / times.length;
            const fastest = times[times.length - 1];
            const slowest = times[0];

            let content = `
                <h3>Execution Time Analysis</h3>
                <div style="background: #f8fafc; padding: 20px; border-radius: 10px; margin: 15px 0;">
                    <h4 style="color: #1a1a2e; margin-bottom: 15px;">Summary:</h4>
                    <p style="font-size: 1.1em;"><strong>Total Time:</strong> ${{totalTime.toFixed(2)}}s</p>
                    <p style="font-size: 1.1em;"><strong>Average Time:</strong> ${{avgTime.toFixed(2)}}s</p>
                    <p style="font-size: 1.1em; color: #00ff88;"><strong>Fastest:</strong> ${{fastest.name}} (${{fastest.time}}s)</p>
                    <p style="font-size: 1.1em; color: #ff2e63;"><strong>Slowest:</strong> ${{slowest.name}} (${{slowest.time}}s)</p>
                </div>
                <h4 style="margin-top: 20px;">Test Execution Times (sorted):</h4>
            `;

            times.forEach((t, idx) => {{
                content += `
                    <div style="background: #f8fafc; padding: 10px; border-radius: 5px; margin: 5px 0;">
                        <strong>${{idx + 1}}. ${{t.name}}</strong>: ${{t.time}}s
                    </div>
                `;
            }});

            showModal('Execution Time Details', content);
        }}

        // Scroll to results section
        function scrollToResults() {{
            setTimeout(() => {{
                document.querySelector('.results-section').scrollIntoView({{ behavior: 'smooth' }});
            }}, 300);
        }}
    </script>
</body>
</html>
        '''

        return html

    def _generate_test_data_json(self, test_results: List[Dict]) -> str:
        """Generate JSON string for test results data"""
        import json
        return json.dumps(test_results)

    def _generate_test_cases_json(self, test_cases: List[Dict]) -> str:
        """Generate JSON string for test cases data"""
        import json
        return json.dumps(test_cases)
