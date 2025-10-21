from celery import shared_task
from ads.models import Ad, AdView, AdResponse

@shared_task
def update_ads_statistics(ad_id):
    """Обновление статистики просмотров и откликов"""
    ad = Ad.objects.get(id=ad_id)
    views_count = AdView.objects.filter(ad=ad).count()
    responses_count = AdResponse.objects.filter(ad=ad).count()

    ad.views_count = views_count
    ad.responses_count = responses_count
    ad.save()
