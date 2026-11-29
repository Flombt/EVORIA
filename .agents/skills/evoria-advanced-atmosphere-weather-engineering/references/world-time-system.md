# Horloge et calendrier

Conserve un instant canonique en secondes `double` depuis une époque déclarée ou en ticks entiers. Affiche la date locale en la dérivant de l’UTC et du fuseau choisi. La longitude est une donnée astronomique et le fuseau une convention d’affichage. Documente la politique des secondes intercalaires. Une conversion UT1 ou TT appartient à l’éphéméride selon son contrat. Un calendrier fictif déclare année, journée, obliquité et orbites propres. [IERS, échelles de temps](https://www.iers.org/iers/en/service/faqs/time/whatithetimeargumentforusingiersproducts-157)

| Commande | Sémantique |
|---|---|
| Avancer | `t += deltaMonotone * scale`. Conserver le reste du pas fixe à travers les frames et servir un instant interpolé au rendu. |
| Pause environnementale | Conserver l’heure et les stocks. Garder l’inspection caméra disponible selon l’outil. |
| Accélération | Intégrer les stocks par pas bornés ou par taux intégrés. Échantillonner les événements transitoires dans des intervalles disjoints. |
| Aller à une date | Reconstruire l’astronomie. Reprendre la météo depuis le dernier instantané rejouable ou le preset de démonstration. Invalider les historiques et événements ponctuels devenus obsolètes. |
| Sauvegarder | Sérialiser époque, instant, version, états actifs, progression des générateurs et stocks. |

Teste l’horodatage monotone pendant 24 h avec des frames variables, à minuit, sur une année bissextile, en pause et à vitesse élevée. Compare deux sessions au même instant et demande que les événements persistants se retrouvent au même état. Les conversions angulaires et les critères d’éphéméride sont dans [calculs astronomiques](astronomical-calculations.md).
