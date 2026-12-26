// Client API Flutter — patron complet : http + JSON + token persistant.
//
// À retenir :
// - Le token vit dans shared_preferences (jamais en dur dans le code).
// - Toute réponse non-2xx devient une Exception lisible côté UI.
// - Le décodage JSON est défensif : un champ absent ne doit pas planter l'app.

import 'dart:convert';

import 'package:http/http.dart' as http;
import 'package:shared_preferences/shared_preferences.dart';

class ApiClient {
  ApiClient({required this.baseUrl});

  /// Ex. http://10.0.2.2:8000/api sur émulateur Android (pointe vers le PC hôte).
  final String baseUrl;

  Future<Map<String, String>> _headers() async {
    final prefs = await SharedPreferences.getInstance();
    final token = prefs.getString('token');
    return {
      'Accept': 'application/json',
      'Content-Type': 'application/json',
      if (token != null) 'Authorization': 'Bearer $token',
    };
  }

  Future<dynamic> _requete(String methode, String chemin, {Object? corps}) async {
    final uri = Uri.parse('$baseUrl$chemin');
    final headers = await _headers();
    late http.Response reponse;
    if (methode == 'GET') {
      reponse = await http.get(uri, headers: headers);
    } else if (methode == 'POST') {
      reponse = await http.post(uri, headers: headers, body: jsonEncode(corps));
    } else {
      throw UnsupportedError('Méthode $methode non supportée');
    }
    if (reponse.statusCode < 200 || reponse.statusCode >= 300) {
      throw Exception('Erreur ${reponse.statusCode} sur $chemin');
    }
    if (reponse.body.isEmpty) return null;
    return jsonDecode(reponse.body);
  }

  Future<List<Passage>> passages() async {
    final brut = await _requete('GET', '/passages') as List;
    return brut.map((e) => Passage.fromJson(e as Map<String, dynamic>)).toList();
  }

  Future<void> connecter(String email, String motDePasse) async {
    final rep = await _requete('POST', '/login', corps: {
      'email': email,
      'password': motDePasse,
    }) as Map<String, dynamic>;
    final prefs = await SharedPreferences.getInstance();
    await prefs.setString('token', rep['token'] as String);
  }

  Future<void> favoriser(int id) async {
    final prefs = await SharedPreferences.getInstance();
    final favoris = prefs.getStringList('favoris') ?? [];
    if (!favoris.contains('$id')) favoris.add('$id');
    await prefs.setStringList('favoris', favoris);
  }
}

class Passage {
  const Passage({
    required this.id,
    required this.typeVehicule,
    required this.vitesseKmh,
    required this.infraction,
  });

  final int id;
  final String typeVehicule;
  final double vitesseKmh;
  final bool infraction;

  factory Passage.fromJson(Map<String, dynamic> json) {
    return Passage(
      id: (json['id'] as num?)?.toInt() ?? 0,
      typeVehicule: json['type_vehicule']?.toString() ?? 'Inconnu',
      vitesseKmh: (json['vitesse_kmh'] as num?)?.toDouble() ?? 0,
      infraction: json['infraction'] == true || json['infraction'] == 1,
    );
  }
}
