// Application mobile complète (Module 3) — liste + détail + favoris persistés.
// À copier dans lib/main.dart après `flutter create .` puis branche ApiClient
// sur ton API Laravel (Module 2) : même endpoints, même token Sanctum.

import 'package:flutter/material.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'api_client.dart';

void main() => runApp(const MonApp());

class MonApp extends StatelessWidget {
  const MonApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Passages',
      theme: ThemeData(useMaterial3: true),
      home: const EcranPassages(),
    );
  }
}

class EcranPassages extends StatefulWidget {
  const EcranPassages({super.key});

  @override
  State<EcranPassages> createState() => _EcranPassagesState();
}

class _EcranPassagesState extends State<EcranPassages> {
  // Données simulées par défaut ; remplace par api.passages() quand l'API tourne.
  List<Passage> _passages = const [
    Passage(id: 1, typeVehicule: 'Voiture', vitesseKmh: 62, infraction: true),
    Passage(id: 2, typeVehicule: 'Moto', vitesseKmh: 44, infraction: false),
  ];
  final Set<int> _favoris = {};

  @override
  void initState() {
    super.initState();
    _chargerFavoris();
  }

  Future<void> _chargerFavoris() async {
    final prefs = await SharedPreferences.getInstance();
    final bruts = prefs.getStringList('favoris') ?? [];
    setState(() => _favoris.addAll(bruts.map(int.parse)));
  }

  Future<void> _basculerFavori(Passage p) async {
    setState(() => _favoris.contains(p.id) ? _favoris.remove(p.id) : _favoris.add(p.id));
    final prefs = await SharedPreferences.getInstance();
    await prefs.setStringList('favoris', _favoris.map((e) => '$e').toList());
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Passages récents')),
      body: ListView.builder(
        itemCount: _passages.length,
        itemBuilder: (context, index) {
          final p = _passages[index];
          final estFavori = _favoris.contains(p.id);
          return ListTile(
            leading: Icon(
              p.infraction ? Icons.warning : Icons.check_circle,
              color: p.infraction ? Colors.red : Colors.green,
            ),
            title: Text('${p.typeVehicule} — ${p.vitesseKmh.toStringAsFixed(0)} km/h'),
            subtitle: Text(p.infraction ? 'Infraction' : 'Conforme'),
            trailing: IconButton(
              icon: Icon(estFavori ? Icons.star : Icons.star_border),
              onPressed: () => _basculerFavori(p),
            ),
            onTap: () => Navigator.push<Route<void>>(
              context,
              MaterialPageRoute<void>(builder: (_) => EcranDetail(passage: p)),
            ),
          );
        },
      ),
    );
  }
}

class EcranDetail extends StatelessWidget {
  const EcranDetail({super.key, required this.passage});
  final Passage passage;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Détail du passage')),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text('Véhicule : ${passage.typeVehicule}', style: const TextStyle(fontSize: 18)),
            const SizedBox(height: 8),
            Text('Vitesse : ${passage.vitesseKmh.toStringAsFixed(0)} km/h'),
            const SizedBox(height: 8),
            Text(passage.infraction ? 'Infraction détectée' : 'Conforme'),
          ],
        ),
      ),
    );
  }
}
