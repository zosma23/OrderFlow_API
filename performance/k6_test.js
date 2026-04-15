/**
 * ÉTAPE 8 — Test de performance K6
 *
 * Objectif :
 * simuler plusieurs utilisateurs qui créent des commandes.
 *
 * À installer séparément :
 * https://k6.io/
 *
 * Exécution :
 * k6 run performance/k6_test.js
 *
 * TODO :
 * 1. Importer http depuis k6/http
 * 2. Importer check et sleep depuis k6
 * 3. Définir options
 *    - vus
 *    - duration
 *    - thresholds
 * 4. Faire une requête POST vers /orders
 * 5. Vérifier le status 200
 *
 * Exemple de structure :
 *
 * export const options = {
 *   vus: 10,
 *   duration: '10s',
 * };
 *
 * export default function () {
 *   // requête ici
 * }
 *
 * Questions à traiter dans votre compte-rendu :
 * - différence entre moyenne et p95 ?
 * - différence entre load testing et stress testing ?
 * - quand utiliser des stages ?
 */

// 1. Importer http depuis k6/http
import http from 'k6/http';
// 2. Importer check et sleep depuis k6
import { check, sleep } from 'k6';

// 3. Définir options
export const options = {
    vus: 10,             // Nombre d'utilisateurs virtuels
    duration: '10s',     // Durée du test
    thresholds: {        // Seuils de performance
        http_req_failed: ['rate<0.01'],   // Moins de 1% d'échecs
        http_req_duration: ['p(95)<500'], // 95% des requêtes sous 500ms
    },
};

export default function () {
    // 4. Faire une requête POST vers /orders
    // Note : Remplace l'URL par celle de ton API locale (ex: http://localhost:8080/orders)
    const url = 'http://localhost:8080/orders';
    
    const payload = JSON.stringify({
        product_id: 1,
        quantity: 2,
    });

    const params = {
        headers: {
            'Content-Type': 'application/json',
        },
    };

    const res = http.post(url, payload, params);

    // 5. Vérifier le status 200
    check(res, {
        'status is 200': (r) => r.status === 200,
    });

    // Petite pause pour simuler un vrai utilisateur
    sleep(1);
}