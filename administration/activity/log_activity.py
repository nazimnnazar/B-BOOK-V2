# activity/utils.py
from user_auth.activitylog_models import ActivityLog
from administration.activity.constants import ACTIVITY_LABELS

def log_activity(user, action, request=None):
    ip = request.META.get("REMOTE_ADDR") if request else None
    label = ACTIVITY_LABELS.get(action, action) 
    ActivityLog.objects.create(user=user, action=label, ip_address=ip)
