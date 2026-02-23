"""
ASGI config for jitendra_portfolio project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application
from portfolioapp.jitendra_portfolio.main.models import Profile, Skill, Education, Project

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'jitendra_portfolio.settings')

application = get_asgi_application()
