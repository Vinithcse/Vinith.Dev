from django.conf import settings


def portfolio_settings(request):
    return {
        "PORTFOLIO_GITHUB_URL": settings.PORTFOLIO_GITHUB_URL,
        "PORTFOLIO_LINKEDIN_URL": settings.PORTFOLIO_LINKEDIN_URL,
    }
