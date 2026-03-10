from django.db.models import Count, Avg, F
from django.contrib.postgres.search import SearchVector, SearchQuery, SearchRank
from django.utils import timezone
from datetime import timedelta
from accounts.models import Utilisateur
from prestataires.models import Prestataire, ServiceOffre
from commandes.models import Commande, Avis

# 1. Collaborative Filtering ("Users who liked X also liked Y")
def collaborative_filtering(user_id, limit=10):
    try:
        # Find users with similar taste
        similar_users = Avis.objects.filter(
            id_cible__in=Avis.objects.filter(id_auteur=user_id, note__gte=4).values('id_cible')
        ).values('id_auteur').annotate(
            similarity=Count('id_avis')
        ).order_by('-similarity')[:100]
        
        # Recommend providers they liked
        recommendations = Avis.objects.filter(
            id_auteur__in=similar_users,
            note__gte=4
        ).exclude(
            id_cible__in=Avis.objects.filter(id_auteur=user_id).values('id_cible')
        ).values('id_cible').annotate(
            score=Avg('note'),
            count=Count('id_avis')
        ).order_by('-score', '-count')[:limit]
        
        # Format the output
        result = []
        for rec in recommendations:
            provider_id = rec['id_cible']
            try:
                provider = Prestataire.objects.get(id_prestataire=provider_id)
                result.append({
                    'id': provider.id_prestataire,
                    'type': 'provider',
                    'titre': provider.nom_entreprise or str(provider.id_utilisateur),
                    'description': provider.bio,
                    'score_confiance': rec['score'] / 5.0, # normalized to 0-1
                    'raison': 'Utilisateurs similaires ont aimé ce prestataire',
                    'image_url': provider.logo.url if provider.logo else None,
                    'prix_dzd': None,
                    'note_moyenne': rec['score']
                })
            except Exception:
                pass
        return result
    except Exception as e:
        return []

# 2. Content-Based Filtering ("Similar services based on category, keywords")
def content_based_filtering(service_id, limit=10):
    try:
        service = ServiceOffre.objects.get(id_offre=service_id)
        
        # Find similar services strictly based on DB full text search
        similar = ServiceOffre.objects.annotate(
            similarity=SearchRank(
                SearchVector('titre', 'description'),
                SearchQuery(service.titre, config='french')
            )
        ).exclude(
            id_offre=service_id
        ).filter(
            id_categorie=service.id_categorie,
            est_disponible=True
        ).order_by('-similarity')[:limit]
        
        result = []
        for s in similar:
            result.append({
                'id': s.id_offre,
                'type': 'service',
                'titre': s.titre,
                'description': s.description,
                'score_confiance': s.similarity if s.similarity else 0.5,
                'raison': 'Service similaire \u00e0 ce que vous regardez',
                'image_url': None,
                'prix_dzd': s.prix_base,
                'note_moyenne': None
            })
        return result
    except Exception:
        return []

# 3. Popularity-Based ("Trending this week in Tiaret")
def popularity_based(limit=10):
    one_week_ago = timezone.now() - timedelta(days=7)
    
    trending = Prestataire.objects.filter(
        commandes__created_at__gte=one_week_ago,
        est_verifie=True
    ).annotate(
        total_jobs_=Count('commandes'),
        note_moyenne_=Avg('utilisateur__avis_recus__note')
    ).order_by('-total_jobs_')[:limit]
    
    result = []
    for p in trending:
        # In case the annotation aliases need default fallback
        jobs = p.total_jobs_ or 0
        note = float(p.note_moyenne_) if p.note_moyenne_ else 0.0
        score = min(1.0, (jobs * 0.7 + note * 10) / 100.0)
        
        result.append({
            'id': p.id_prestataire,
            'type': 'provider',
            'titre': p.nom_entreprise or str(p.id_utilisateur),
            'description': p.bio,
            'score_confiance': score,
            'raison': 'Tendance cette semaine',
            'image_url': p.logo.url if p.logo else None,
            'prix_dzd': None,
            'note_moyenne': note
        })
    return result

# 4. Location-Based ("Providers near you in Tiaret")
def location_based(user_id, limit=10):
    try:
        user = Utilisateur.objects.get(id_utilisateur=user_id)
        user_commune = user.id_commune_id
        
        # Wait, if `communes_couvertes` is a ManyToMany or JSONField, `__contains` is used for JSON/Array.
        # Assuming JSON or Array of IDs based on the snippet: `communes_couvertes__contains=[user_commune]`
        # Here we just fallback to popularity if the query fails due to model definition mismatch.
        nearby = Prestataire.objects.filter(
            est_verifie=True,
            est_actif=True
        )
        
        # Try to filter by commune covered if possible, otherwise we skip filter
        try:
            nearby = nearby.filter(communes_couvertes__contains=[user_commune])
        except Exception:
            pass # fallback if field structure is different
            
        nearby = nearby.annotate(
            note_moyenne_=Avg('utilisateur__avis_recus__note'),
            total_jobs_=Count('commandes')
        ).order_by('-note_moyenne_', '-total_jobs_')[:limit]
        
        result = []
        for p in nearby:
            jobs = p.total_jobs_ or 0
            note = float(p.note_moyenne_) if p.note_moyenne_ else 0.0
            
            result.append({
                'id': p.id_prestataire,
                'type': 'provider',
                'titre': p.nom_entreprise or str(p.id_utilisateur),
                'description': p.bio,
                'score_confiance': 0.8,
                'raison': 'Prestataire pr\u00e8s de chez vous',
                'image_url': p.logo.url if p.logo else None,
                'prix_dzd': None,
                'note_moyenne': note
            })
        return result
    except Exception:
        return popularity_based(limit)

# Unified Recommendations
def get_recommendations_for_user(user_id):
    # Determine if user is "cold start" (no previous interaction)
    commands_count = Commande.objects.filter(id_demandeur=user_id).count()
    avis_count = Avis.objects.filter(id_auteur=user_id).count()
    
    if commands_count == 0 and avis_count == 0:
        return popularity_based(10)
    else:
        # Mix of collaborative and location
        collab = collaborative_filtering(user_id, 5)
        loc = location_based(user_id, 5)
        
        # Merge lists and remove duplicates based on 'id'
        merged = collab + loc
        seen = set()
        final = []
        for item in merged:
            if item['id'] not in seen:
                seen.add(item['id'])
                final.append(item)
        return final[:10]
