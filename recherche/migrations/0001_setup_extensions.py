from django.db import migrations
from django.contrib.postgres.operations import TrigramExtension, UnaccentExtension

class Migration(migrations.Migration):

    dependencies = [
        # Dépend des migrations initiales des groupes existants
        ('prestataires', '0001_initial'),
        ('accounts', '0001_initial'),
    ]

    operations = [
        # Activer Trigram Similarity pour la recherche floue
        TrigramExtension(),
        # Activer Unaccent pour ignorer les accents ('é' = 'e')
        UnaccentExtension(),
    ]
