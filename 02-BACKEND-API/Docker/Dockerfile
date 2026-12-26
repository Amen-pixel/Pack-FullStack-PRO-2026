# Image API PHP — dépendances AVANT le code (layer cache efficace)
FROM php:8.2-cli

# Extensions PHP nécessaires (pdo_mysql pour MySQL)
RUN apt-get update \
    && apt-get install -y --no-install-recommends git unzip libzip-dev \
    && docker-php-ext-install pdo_mysql zip \
    && rm -rf /var/lib/apt/lists/*

# Composer (récupéré depuis l'image officielle, pas téléchargé à la main)
COPY --from=composer:2 /usr/bin/composer /usr/bin/composer

WORKDIR /var/www/html

# 1) Dépendances d'abord : cette layer ne change que si composer.json/lock changent
COPY composer.json composer.lock ./
RUN composer install --no-interaction --prefer-dist --no-scripts

# 2) Puis le code source
COPY . .

EXPOSE 8000
CMD ["php", "artisan", "serve", "--host=0.0.0.0", "--port=8000"]
