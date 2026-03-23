import 'package:flutter/material.dart';
import 'data/leaderboard_service.dart';

class LeaderboardPage extends StatefulWidget {
  const LeaderboardPage({super.key});

  @override
  State<LeaderboardPage> createState() => _LeaderboardPageState();
}

class _LeaderboardPageState extends State<LeaderboardPage> {
  List data = [];
  bool loading = true;

  @override
  void initState() {
    super.initState();
    load();
  }

  Future<void> load() async {
    final res = await LeaderboardService.getLeaderboard();

    setState(() {
      data = res;
      loading = false;
    });
  }

  @override
  Widget build(BuildContext context) {
    if (loading) return const CircularProgressIndicator();

    return Scaffold(
      appBar: AppBar(title: const Text("Leaderboard")),
      body: ListView.builder(
        itemCount: data.length,
        itemBuilder: (context, i) {
          final user = data[i];

          return ListTile(
            leading: Text("#${i + 1}"),
            title: Text(user["email"]),
            trailing: Text("${user["profit"]}"),
          );
        },
      ),
    );
  }
}