import 'package:flutter/material.dart';

import 'features/auth/auth_page.dart';
import 'features/auth/auth_service.dart';
import 'features/auth/domain/user_model.dart';

import 'features/home/home_page.dart';
import 'features/predictions/predictions_page.dart';
import 'features/coupon/coupon_page.dart';
import 'features/live/live_page.dart';
import 'features/bankroll/bankroll_page.dart';
import 'features/performance/performance_page.dart';

import 'features/subscription/data/subscription_service.dart';
import 'features/subscription/presentation/paywall_page.dart';

import 'features/admin/admin_page.dart';

void main() {
  runApp(const BetMindApp());
}

class BetMindApp extends StatelessWidget {
  const BetMindApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'BetMind AI',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        useMaterial3: true,
        colorSchemeSeed: Colors.green,
      ),
      home: const AuthGate(),
    );
  }
}

class AuthGate extends StatefulWidget {
  const AuthGate({super.key});

  @override
  State<AuthGate> createState() => _AuthGateState();
}

class _AuthGateState extends State<AuthGate> {
  late Future<bool> _sessionFuture;

  @override
  void initState() {
    super.initState();
    _sessionFuture = AuthService.hasValidSession();
  }

  @override
  Widget build(BuildContext context) {
    return FutureBuilder<bool>(
      future: _sessionFuture,
      builder: (context, snapshot) {
        if (snapshot.connectionState == ConnectionState.waiting) {
          return const _SplashLoadingView();
        }

        if (snapshot.hasError) {
          return const AuthPage();
        }

        final isLoggedIn = snapshot.data ?? false;

        if (isLoggedIn) {
          return const MainNavigationPage();
        }

        return const AuthPage();
      },
    );
  }
}

class MainNavigationPage extends StatefulWidget {
  const MainNavigationPage({super.key});

  @override
  State<MainNavigationPage> createState() => _MainNavigationPageState();
}

class _MainNavigationPageState extends State<MainNavigationPage> {
  int _selectedIndex = 0;
  bool _checkedPaywall = false;

  late Future<UserModel?> _userFuture;

  final List<Widget> _pages = const [
    HomePage(),
    PredictionsPage(),
    CouponPage(),
    LivePage(),
    BankrollPage(),
    PerformancePage(),
  ];

  @override
  void initState() {
    super.initState();
    _userFuture = SubscriptionService.getUser();
    _checkAndShowPaywall();
  }

  Future<void> _checkAndShowPaywall() async {
    if (_checkedPaywall) return;
    _checkedPaywall = true;

    final isPremium = await SubscriptionService.isPremium();

    if (!mounted) return;

    if (!isPremium) {
      WidgetsBinding.instance.addPostFrameCallback((_) async {
        if (!mounted) return;

        await Navigator.push(
          context,
          MaterialPageRoute(
            builder: (_) => const PaywallPage(),
          ),
        );

        if (!mounted) return;
        setState(() {
          _userFuture = SubscriptionService.getUser(forceRefresh: true);
        });
      });
    }
  }

  Future<void> _refreshUser() async {
    setState(() {
      _userFuture = SubscriptionService.getUser(forceRefresh: true);
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text("BetMind AI"),
        actions: [
          FutureBuilder<UserModel?>(
            future: _userFuture,
            builder: (context, snapshot) {
              final user = snapshot.data;

              if (user == null || user.isAdmin != true) {
                return const SizedBox.shrink();
              }

              return IconButton(
                icon: const Icon(Icons.admin_panel_settings),
                onPressed: () async {
                  await Navigator.push(
                    context,
                    MaterialPageRoute(
                      builder: (_) => const AdminPage(),
                    ),
                  );
                  await _refreshUser();
                },
              );
            },
          ),
        ],
      ),
      body: _pages[_selectedIndex],
      bottomNavigationBar: NavigationBar(
        selectedIndex: _selectedIndex,
        onDestinationSelected: (index) {
          setState(() {
            _selectedIndex = index;
          });
        },
        destinations: const [
          NavigationDestination(
            icon: Icon(Icons.home_outlined),
            selectedIcon: Icon(Icons.home),
            label: 'Ana Sayfa',
          ),
          NavigationDestination(
            icon: Icon(Icons.analytics_outlined),
            selectedIcon: Icon(Icons.analytics),
            label: 'Tahminler',
          ),
          NavigationDestination(
            icon: Icon(Icons.confirmation_number_outlined),
            selectedIcon: Icon(Icons.confirmation_number),
            label: 'Kupon',
          ),
          NavigationDestination(
            icon: Icon(Icons.live_tv_outlined),
            selectedIcon: Icon(Icons.live_tv),
            label: 'Canlı',
          ),
          NavigationDestination(
            icon: Icon(Icons.account_balance_wallet_outlined),
            selectedIcon: Icon(Icons.account_balance_wallet),
            label: 'Bankroll',
          ),
          NavigationDestination(
            icon: Icon(Icons.show_chart_outlined),
            selectedIcon: Icon(Icons.show_chart),
            label: 'Performans',
          ),
        ],
      ),
    );
  }
}

class _SplashLoadingView extends StatelessWidget {
  const _SplashLoadingView();

  @override
  Widget build(BuildContext context) {
    return const Scaffold(
      body: Center(
        child: CircularProgressIndicator(),
      ),
    );
  }
}