import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'package:shared_preferences/shared_preferences.dart';

class ParcelsPage extends StatefulWidget {
  const ParcelsPage({super.key});
  @override
  State<ParcelsPage> createState() => _ParcelsPageState();
}

class _ParcelsPageState extends State<ParcelsPage> {
  List parcels = [];

  @override
  void initState() {
    super.initState();
    load();
  }

  Future<void> load() async {
    final prefs = await SharedPreferences.getInstance();
    final r = await http.get(Uri.parse('https://api.example.com/parcels?resident=${prefs.getString('resident')}'));
    setState(() => parcels = jsonDecode(r.body));
  }

  Future<void> open(int id) async {
    final prefs = await SharedPreferences.getInstance();
    await http.post(Uri.parse('https://api.example.com/parcels/$id/open'), headers: {'X-Resident': prefs.getString('resident')!});
    ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Open')));
  }

  @override
  Widget build(BuildContext context) => ListView(
        children: [
          for (final p in parcels) ListTile(title: Text('Box ${p['box']}'), onTap: () => open(p['id'])),
        ],
      );
}
