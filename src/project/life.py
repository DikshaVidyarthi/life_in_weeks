import streamlit as st

import pandas as pd
from datetime import datetime, date
import math


def calculate_life_metrics(birth_date, expected_lifespan):
    """Calculate various life metrics based on birth date and expected lifespan."""
    current_date = datetime.now().date()

    # Calculate age in years
    age_years = (current_date - birth_date).days / 365.25

    # Calculate total weeks in expected life
    total_weeks_life = expected_lifespan * 52.18  # More precise weeks per year

    # Calculate weeks lived
    weeks_lived = age_years * 52.18

    # Calculate weeks remaining
    weeks_remaining = total_weeks_life - weeks_lived

    # Calculate percentages
    percentage_lived = (weeks_lived / total_weeks_life) * 100
    percentage_remaining = 100 - percentage_lived

    # Calculate additional metrics
    weekends_remaining = weeks_remaining * 2  # 2 weekend days per week

    # Summer months remaining (assume 3 summer months per year)
    years_remaining = expected_lifespan - age_years
    summer_months_remaining = years_remaining * 3

    # Sleeping days remaining (7 hours sleep = 7/24 of a day)
    days_remaining = weeks_remaining * 7
    sleeping_days_remaining = days_remaining * (7 / 24)

    return {
        'age_years': age_years,
        'total_weeks_life': total_weeks_life,
        'weeks_lived': weeks_lived,
        'weeks_remaining': weeks_remaining,
        'percentage_lived': percentage_lived,
        'percentage_remaining': percentage_remaining,
        'weekends_remaining': weekends_remaining,
        'summer_months_remaining': summer_months_remaining,
        'sleeping_days_remaining': sleeping_days_remaining,
        'years_remaining': years_remaining,
    }


def main():
    # Custom CSS for better styling
    st.markdown("""
<style>
.main-header {
    font-size: 3rem;
    font-weight: bold;
    text-align: center;
    color: #1f77b4;
    margin-bottom: 0.5rem;
}
.sub-header {
    font-size: 1.2rem;
    text-align: center;
    color: #666;
    margin-bottom: 2rem;
}
.metric-card {
    background-color: #f0f2f6;
    padding: 1rem;
    border-radius: 0.5rem;
    border-left: 4px solid #1f77b4;
    margin: 0.5rem 0;
}
.warning-card {
    background-color: #fff3cd;
    border-left: 4px solid #ffc107;
}
.success-card {
    background-color: #d4edda;
    border-left: 4px solid #28a745;
}
.info-card {
    background-color: #d1ecf1;
    border-left: 4px solid #17a2b8;
}
</style>
""", unsafe_allow_html=True)

    # Main title
    st.markdown('<div class="main-header">🧮 LifeWeek Counter</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Visualize your life in weeks - Make every week count!</div>', unsafe_allow_html=True)

    # Input section
    st.header("🧑 Tell us about yourself")

    col1, col2 = st.columns(2)

    with col1:
        birth_date = st.date_input(
            "🎂 Your Date of Birth",
            value=date(1990, 1, 1),
            min_value=date(1900, 1, 1),
            max_value=datetime.now().date(),
        )

    with col2:
        expected_lifespan = st.number_input(
            "🔮 Expected Lifespan (years)",
            min_value=50,
            max_value=120,
            value=80,
            step=1,
            help="Global average life expectancy is around 73 years",
        )

    if st.button("🧮 Calculate My Life Metrics", type="primary"):
        if birth_date and expected_lifespan:
            metrics = calculate_life_metrics(birth_date, expected_lifespan)

            # Check if person has exceeded expected lifespan
            if metrics['weeks_remaining'] < 0:
                st.error("🎉 Congratulations! You've exceeded your expected lifespan. You're living bonus time!")
                metrics['weeks_remaining'] = 0
                metrics['percentage_remaining'] = 0

            # Main metrics display
            st.header("📊 Your Life Dashboard")

            # Key metrics in columns
            col1, col2, col3, col4, col5 = st.columns(5)

            with col1:
                st.metric(
                    label="📅 Weeks Lived",
                    value=f"{int(metrics['weeks_lived']):,}",
                    help="Total weeks you've been alive"
                )

            with col2:
                st.metric(
                    label="⏳ Weeks Remaining",
                    value=f"{int(metrics['weeks_remaining']):,}",
                    help="Estimated weeks left in your life"
                )

            with col3:
                st.metric(
                    label="🎂 Years Left to Live",
                    value=f"{metrics['years_remaining']:.1f}",
                    help="Estimated years remaining in your life"
                )

            with col4:
                st.metric(
                    label="📈 Life Lived",
                    value=f"{metrics['percentage_lived']:.1f}%",
                    help="Percentage of expected life already lived"
                )

            with col5:
                st.metric(
                    label="📉 Life Remaining",
                    value=f"{metrics['percentage_remaining']:.1f}%",
                    help="Percentage of expected life remaining"
                )

            # Progress bar
            st.subheader("📈 Life Progress")
            progress_value = min(metrics['percentage_lived'] / 100, 1.0)
            st.progress(progress_value)

            age_text = f"You are {metrics['age_years']:.1f} years old"
            if progress_value < 0.25:
                stage = "Early Life - Full of possibilities! 🌱"
            elif progress_value < 0.5:
                stage = "Prime Years - Make them count! 💪"
            elif progress_value < 0.75:
                stage = "Experienced Years - Wisdom gained! 🧠"
            else:
                stage = "Golden Years - Cherish every moment! ✨"

            st.info(f"{age_text} {stage}")

            # Fun metrics cards
            st.header("💖 Interesting Metrics")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.markdown(
                    f"""
<div class="metric-card info-card">
    <h3>🗓️ Weekends Left</h3>
    <h2>{int(metrics['weekends_remaining']):,} days</h2>
    <p>That's {int(metrics['weekends_remaining']/365):,} years of weekends!</p>
</div>
""",
                    unsafe_allow_html=True
                )

            with col2:
                st.markdown(
                    f"""
<div class="metric-card success-card">
    <h3>☀️ Summer Months Left</h3>
    <h2>{int(metrics['summer_months_remaining']):,} months</h2>
    <p>About {int(metrics['summer_months_remaining']/12):,} summers to enjoy!</p>
</div>
""",
                    unsafe_allow_html=True
                )

            with col3:
                st.markdown(
                    f"""
<div class="metric-card warning-card">
    <h3>😴 Sleep Time Remaining</h3>
    <h2>{int(metrics['sleeping_days_remaining']):,} days</h2>
    <p>{metrics['sleeping_days_remaining']/365:.1f} years of sleep ahead!</p>
</div>
""",
                    unsafe_allow_html=True
                )

            # Additional insights
            st.header("🧠 Life Insights")

            insights = []

            if metrics['weeks_remaining'] > 2000:
                insights.append("💡 You have over 2,000 weeks ahead — that's plenty of time for multiple careers, adventures, and dreams!")
            elif metrics['weeks_remaining'] > 1000:
                insights.append("🌟 With over 1,000 weeks remaining, you have time for significant life changes and new pursuits!")
            elif metrics['weeks_remaining'] > 500:
                insights.append("✨ With 500+ weeks ahead, focus on what truly matters and make meaningful connections!")
            else:
                insights.append("💎 Time is precious — focus on experiences over possessions and relationships over achievements!")

            if metrics['percentage_lived'] < 50:
                insights.append("🎉 You're not even halfway through your expected life — so much potential ahead!")
            else:
                insights.append("💗 You're in the wise half of your life — use your experience to make a difference!")

            # Weekend insight
            weekend_years = int(metrics['weekends_remaining'] / 365)
            insights.append(f"📅 You have approximately {weekend_years} years worth of weekends left — plan some amazing adventures!")

            # Display insights
            for insight in insights:
                st.info(insight)

            # Call to action
            st.header("❤️ Make It Count")
            st.markdown("""
**Remember:** This calculator is a reminder that time is finite and precious. Use it as motivation to:

- Set meaningful goals
- Spend time with loved ones
- Explore new experiences
- Never stop learning
- Make a positive impact
- Practice gratitude daily

*Life is not just about the number of weeks, but about making each week meaningful!*
""")

    # Footer
    st.markdown("---")
    st.markdown(
        """
<div style='text-align: center; color: #666; font-size: 0.9rem;'>
💡 Remember: This is an estimate based on your inputs. Live fully, love deeply, and make every week count!
</div>
""",
        unsafe_allow_html=True
    )


# Initialize the page and run the calculator
# init_page("🧮 LifeWeek Counter")
main()
