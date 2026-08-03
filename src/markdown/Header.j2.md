{% if cv.name %}
# {{ cv.name }} – Lebenslauf
{% endif %}

{% if cv.phone %}
- Telefon: {{cv.phone|replace("tel:", "")|replace("-"," ")}}
{% endif %}
{% if cv.email %}
- E-Mail: [{{cv.email}}](mailto:{{cv.email}})
{% endif %}
{% if cv.location %}
- Wohnort: {{cv.location}}
{% endif %}
{% if cv.website %}
- Website: [{{cv.website|replace("https://","")|replace("/","")}}]({{cv.website}})
{% endif %}
{% if cv.social_networks %}
    {% for network in cv.social_networks %}
- {{network.network}}: [{{network.username}}]({{network.url}})
    {% endfor %}
{% endif %}
