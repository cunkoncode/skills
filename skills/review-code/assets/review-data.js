/*
  Schema and sample for review-map.html (neutral names). Reference only: the shipped file is the single HTML, with the data object pasted in place of the REVIEW_DATA_HERE marker line
  Keep the shape. Ids and numbers must match the written report. Evidence paths are relative to meta.root.
  A deep-check view (arch, flows, code, endpoints, compare, conv) with no data shows "Not done" plus the reason in skipped.

  meta        title, subtitle, kind, date, key (storage key for review status), root (absolute repo path, for vscode:// links),
              facts {label: value} shown top right, verdict (1-3 sentences), scope, standardLabel, standardName, subjectName
  labels      {"English UI text": "translation"}        optional, when the report is not in English
  skipped     {viewId: why}                             only for a view that does not apply or could not be done
  coverage    out[], notCovered[], unverified[]         (an unread in-scope area is never "out")
  fixOrder    [text]                                    ordered by risk
  findings    {id, sev: critical|high|medium|low|smell|good, cat, title, what, impact, std, fix, ev: [[file,line,note]], inferred,
               nodes: [architecture node ids], edges: [[a,b]], classes: [code class ids]}
  ratio       {total, fix, note, tiers [{label,files,total}], rules [{rule,label,files}], areas [{label,files,total}]}   files = number of files with a violation
  files       [{file, lines, v: [[ruleId,detail,line]], target}]   one entry per file to fix;  fileRules {ruleId: name}   filesNote
              rule ids starting with A are structural (red), D and E style (yellow), others orange
  graph       zone {label,cols:[ids]}  cols [{id,name}]  nodes [{id,label,sub,col,kind: service|caller|external|store|danger|ghost,lines,note,files}]
              edges [{a,b,status: ok|dev|wrong|missing,label,note}]
  flows       [{id,title,desc, standard:{actors,steps,note}, current:{...}}]   step {f,t (actor index), l (label), s: ok|warn|bad, id (finding), dash}
  code        layers [{id,name,external}]  allowed {layerId:[layerIds it may use]}  bigClass (lines, default 500)
              classes [{id,label,layer,group (folder),file,line,lines,note,misplaced (where it belongs)}]   deps [[fromClassId,toClassId]]
  endpoints   {title,desc, guards [{id,label,tone: bad|warn|caution|info|ok}], rows [{route,action,file,line,guard,perm,note,finding}]}
              every entry point: HTTP routes, RPCs, message consumers, scheduled jobs, tools. finding = id or [ids]
  compare     [{group,topic, cells [one text per column], status: ok|dev|wrong|missing|na, finding}]   compareColumns names the columns
  conventions {desc, metrics [{label,value,sev}], limits {method,nesting}, rules [{id,group,rule,std,here,status,ev:[[file,line]],finding}],
               hotspots [{name,file,line,lines,nesting,finding}], docDebt [{area,missing,total}], roadmap [text]}
*/
window.REVIEW_DATA = {
  meta: {
    title: 'orders-service review',
    subtitle: 'Static review against reference-service and its ADRs. Sample data: replace with the real review.',
    kind: 'Code review', date: '2026-01-15', key: 'orders-sample', root: '/path/to/orders-service',
    standardLabel: 'What the reference does', standardName: 'reference-service', subjectName: 'orders-service',
    facts: {Scope: 'Whole service', Standard: 'reference-service + ADR 1-21', Method: 'Static, not built or run', Coverage: 'Partial'},
    scope: 'Whole repository, read statically. Shared libraries overlaid by the build are not reviewed.',
    verdict: 'Partial review. The order flow is well built (idempotent writes, parameterised SQL, dead-letter queue), but it should not go to a multi-tenant environment yet: authorization fails open when Identity is down, nothing filters data by tenant, and the payment sync disagrees with the Payment contract.'
  },
  coverage: {
    out: ['Shared libraries (overlaid at build)'],
    notCovered: ['Reporting module', 'CSV exporters'],
    unverified: ['Behaviour with a running Identity or Payment']
  },
  fixOrder: ['Close the exposure and fail closed (C1, C2)', 'Tenant model and filters (H1)', 'Payment client contract (H2)', 'Durable writes (H3)', 'Remove dead wrappers and duplicate loops (S1, S2)', 'Tests for the pure functions (L1)'],
  findings: [
    {id:'C1', classes:['AuthClient','AuthService'], sev:'critical', cat:'Security', title:'Authorization fails open when Identity is down',
     what:'When the Identity call throws, every permission ending in ":view" is allowed and the permitted-domain list becomes "all". An outage turns every authenticated user into a reader of all tenants.',
     impact:'Any authenticated user reads every tenant during an Identity outage.',
     std:'Reference throws an upstream-unavailable error; the global handler turns it into 503 (fail-closed).',
     fix:'Catch the RPC error and throw the upstream-unavailable error; delete the view-permission shortcut.',
     ev:[['Infrastructure/AuthClient.cs',58,'catch allows every :view permission'],['Infrastructure/AuthClient.cs',104,'permitted domains fall back to "all"']],
     nodes:['AuthClient','AuthService','Identity'], edges:[['AuthClient','Identity'],['AuthService','AuthClient']]},
    {id:'C2', classes:['Program'], sev:'critical', cat:'Security', title:'Identity header can be forged from a browser',
     what:'The service trusts a user-id header, enables CORS for any origin and exposes a NodePort, so any web page can call it as the admin id.',
     std:'CORS lives only at the gateway; the service is not reachable from outside.',
     fix:'Remove CORS from the service, close the NodePort, accept traffic only from the gateway.',
     ev:[['Program.cs',46,'AllowAnyOrigin / AllowAnyHeader'],['deploy/service.yaml',12,'NodePort 30188']], nodes:['Program','Browser'], edges:[['Browser','OrdersController']]},
    {id:'H1', classes:['AuthService','OrderService','OrdersController'], sev:'high', cat:'Security', title:'No tenant filter on list and update paths',
     what:'The scope helper always returns null, so per-resource paths deny domain-scoped users while list and update paths only check that the caller has the permission somewhere, then return every row.',
     std:'The reference filters by the caller\'s permitted domains and checks the resource\'s domain in the handler.',
     fix:'Store a domain on orders and customers, filter queries by permitted domains, check the real domain per resource.',
     ev:[['Application/AuthService.cs',83,'scope helper returns null'],['Application/OrderService.cs',34,'list: permission checked, rows not filtered']],
     nodes:['AuthService','OrderService','OrdersController'], edges:[['OrdersController','AuthService']]},
    {id:'H2', classes:['PaymentClient','PaymentConsumer'], sev:'high', cat:'Contract', title:'Payment client disagrees with the Payment contract',
     what:'Field numbers drift from field 3 on, no caller identity is sent, the address points at the Identity port, and errors become null so the consumer commits the offset and the message is lost.',
     std:'The reference copies the proto unchanged, sends the system-user header and throws on upstream errors.',
     fix:'Copy the owner\'s proto, send the header, fix the address, throw instead of returning null, commit only after success.',
     ev:[['Protos/payment.proto',48,'field numbers differ'],['Clients/PaymentClient.cs',67,'returns null on error'],['Messaging/PaymentConsumer.cs',317,'skip and commit']],
     inferred:false, nodes:['PaymentClient','PaymentConsumer','Payment'], edges:[['PaymentClient','Payment'],['PaymentConsumer','PaymentClient']]},
    {id:'H3', classes:['AuditLogWriter'], sev:'high', cat:'Reliability', title:'Audit log is reported durable before it is',
     what:'With batching on, append only queues the row; a failed flush logs and drops the batch while the caller still sees success.',
     std:'The reference writes through an outbox and acknowledges only after the insert.',
     fix:'Acknowledge after the flush, or write through an outbox.',
     ev:[['Persistence/AuditLogWriter.cs',212,'flush failure swallowed']], inferred:true, nodes:['AuditLogWriter','ClickHouse'], edges:[['AuditLogWriter','ClickHouse']]},
    {id:'M1', classes:['AuthClient'], sev:'medium', cat:'Reliability', title:'Permission cache outlives revocation',
     what:'Permissions are cached for two minutes per replica and never invalidated.', std:'The reference does not cache, or invalidates on the permission event.',
     fix:'Drop the cache or invalidate on the permission event.', ev:[['Infrastructure/AuthClient.cs',15,'2-minute memory cache']], nodes:['AuthClient'], edges:[]},
    {id:'L1', sev:'low', cat:'Quality', title:'No test project', what:'The solution has no tests; the pure functions are the cheapest place to start.',
     fix:'Add tests for the parsers and the retry calculation first.', ev:[['Orders.csproj',1,'no test project referenced']], nodes:['OrderService'], edges:[]},
    {id:'S1', classes:['OrderRepository','CustomerRepository'], sev:'smell', cat:'Code smell', title:'Two batch writers share one skeleton', what:'The order and customer upsert methods (~250 and ~190 lines) differ only in column names.',
     fix:'Extract a generic batch upsert.', ev:[['Persistence/OrderRepository.cs',24,'upsert, 250 lines'],['Persistence/CustomerRepository.cs',23,'upsert, 190 lines']], nodes:['OrderRepository','CustomerRepository'], edges:[]},
    {id:'G1', sev:'good', cat:'Keep', title:'Token-based Redis lock with Lua release', what:'Release and renew compare the token inside one Lua script; a good pattern to copy.',
     ev:[['Infrastructure/RedisLock.cs',40,'token compare in Lua']], nodes:['RedisLock'], edges:[]}
  ],
  ratio: {total: 40, fix: 26, note: 'Source files, generated code excluded. A file counts once however many rules it breaks.',
    tiers: [{label:'Structure only',files:9},{label:'Without style rules',files:15}],
    rules: [{rule:'A1',label:'Code of another layer in the folder',files:5},{rule:'D1',label:'Public member without docs',files:22}],
    areas: [{label:'Application',files:9,total:12},{label:'Infrastructure',files:11,total:20}]},
  fileRules: {A1:'Wrong layer', D1:'Missing docs'},
  files: [
    {file:'Application/OrderEndpoints.cs',lines:90,v:[['A1','HTTP endpoints inside Application',12]],target:'Api/Controllers/'},
    {file:'Application/OrderService.cs',lines:842,v:[['D1','14 public members without docs',20]]}
  ],
  graph: {
    zone: {label:'orders-service (one container)', cols:['api','app','infra']},
    cols: [{id:'caller',name:'Callers'},{id:'api',name:'Api'},{id:'app',name:'Application'},{id:'infra',name:'Infrastructure'},{id:'ext',name:'External'}],
    nodes: [
      {id:'Gateway',label:'API gateway',col:'caller',kind:'caller'},
      {id:'Browser',label:'Browser (any origin)',col:'caller',kind:'danger',note:'Reaches the service directly through the NodePort.'},
      {id:'Program',label:'Program.cs',col:'api',kind:'host',lines:175},
      {id:'OrdersController',label:'OrdersController',col:'api',kind:'controller',lines:420,files:['Api/OrdersController.cs']},
      {id:'PaymentConsumer',label:'PaymentConsumer',col:'infra',kind:'consumer',lines:336,files:['Messaging/PaymentConsumer.cs']},
      {id:'AuthService',label:'AuthService',col:'app',kind:'service',lines:120,files:['Application/AuthService.cs']},
      {id:'OrderService',label:'OrderService',col:'app',kind:'service',lines:842,files:['Application/OrderService.cs']},
      {id:'AuthClient',label:'AuthClient',col:'infra',kind:'client',lines:158,files:['Infrastructure/AuthClient.cs']},
      {id:'PaymentClient',label:'PaymentClient',col:'infra',kind:'client',lines:105,files:['Clients/PaymentClient.cs']},
      {id:'OrderRepository',label:'OrderRepository',col:'infra',kind:'repository',lines:706},
      {id:'CustomerRepository',label:'CustomerRepository',col:'infra',kind:'repository',lines:560},
      {id:'AuditLogWriter',label:'AuditLogWriter',col:'infra',kind:'writer',lines:546},
      {id:'RedisLock',label:'RedisLock',col:'infra',kind:'infra',lines:180},
      {id:'Identity',label:'Identity service',col:'ext',kind:'external'},
      {id:'Payment',label:'Payment service',col:'ext',kind:'external'},
      {id:'ClickHouse',label:'ClickHouse',col:'ext',kind:'store'},
      {id:'Postgres',label:'PostgreSQL',col:'ext',kind:'store'}
    ],
    edges: [
      {a:'Gateway',b:'OrdersController',status:'ok',label:'HTTP'},
      {a:'Browser',b:'OrdersController',status:'wrong',label:'direct, any origin (NodePort)'},
      {a:'OrdersController',b:'AuthService',status:'dev',label:'permission checked, no scope'},
      {a:'OrdersController',b:'OrderService',status:'ok'},
      {a:'AuthService',b:'AuthClient',status:'ok'},
      {a:'AuthClient',b:'Identity',status:'wrong',label:'fails open on error'},
      {a:'OrderService',b:'OrderRepository',status:'ok'},
      {a:'OrderService',b:'CustomerRepository',status:'ok'},
      {a:'OrderService',b:'AuditLogWriter',status:'dev',label:'ack before flush'},
      {a:'OrderRepository',b:'Postgres',status:'ok'},
      {a:'CustomerRepository',b:'Postgres',status:'ok'},
      {a:'AuditLogWriter',b:'ClickHouse',status:'dev'},
      {a:'PaymentConsumer',b:'PaymentClient',status:'wrong',label:'errors become null'},
      {a:'PaymentClient',b:'Payment',status:'wrong',label:'proto drift, no caller identity'},
      {a:'OrderService',b:'RedisLock',status:'ok'},
      {a:'Program',b:'OrdersController',status:'ok'},
      {a:'OrderService',b:'PaymentClient',status:'missing',label:'Application should depend on a port, not the client',note:'Layer direction: Application references an Infrastructure class.'}
    ]
  },
  flows: [{
    id:'authz', title:'Authorizing a request',
    desc:'Top: how the reference handles a request and an Identity outage. Bottom: the same path in this service.',
    standard:{actors:['Client','Gateway','Service','Identity'], note:'reference-service',
      steps:[{f:0,t:1,l:'Bearer token',s:'ok'},{f:1,t:2,l:'user-id header',s:'ok'},{f:2,t:3,l:'CheckPermission(user, domain, perm)',s:'ok'},{f:3,t:2,l:'allowed / denied',s:'ok',dash:true},{f:2,t:0,l:'200 / 403 / 503 when Identity fails',s:'ok'}]},
    current:{actors:['Browser','Service','AuthService','Identity'], note:'orders-service',
      steps:[{f:0,t:1,l:'direct call with forged header',s:'bad',id:'C2'},{f:1,t:2,l:'permission check, any domain',s:'bad',id:'H1'},{f:2,t:3,l:'CheckPermission',s:'ok'},{f:3,t:3,l:'RPC error: Identity down',s:'bad'},{f:3,t:2,l:'":view" allowed, domains = all',s:'bad',id:'C1',dash:true},{f:2,t:0,l:'200 with every tenant\'s rows',s:'bad'}]}
  }],
  code: {
    layers: [{id:'api',name:'Api'},{id:'app',name:'Application'},{id:'infra',name:'Infrastructure'},{id:'ext',name:'External',external:true}],
    allowed: {api:['app'], app:[], infra:['app']},
    classes: [
      {id:'Program',layer:'api',group:'Host',file:'Program.cs',lines:175},
      {id:'OrderRoutes',layer:'app',group:'Services',file:'Application/OrderEndpoints.cs',lines:90,misplaced:'Api/Controllers/'},
      {id:'OrdersController',layer:'api',group:'Controllers',file:'Api/OrdersController.cs',lines:620},
      {id:'AuthService',layer:'app',group:'Services',file:'Application/AuthService.cs',lines:120},
      {id:'OrderService',layer:'app',group:'Services',file:'Application/OrderService.cs',lines:842},
      {id:'AuthClient',layer:'infra',group:'Clients',file:'Infrastructure/AuthClient.cs',lines:158},
      {id:'PaymentClient',layer:'infra',group:'Clients',file:'Clients/PaymentClient.cs',lines:105},
      {id:'PaymentConsumer',layer:'infra',group:'Messaging',file:'Messaging/PaymentConsumer.cs',lines:336},
      {id:'OrderRepository',layer:'infra',group:'Persistence',file:'Persistence/OrderRepository.cs',lines:706},
      {id:'CustomerRepository',layer:'infra',group:'Persistence',file:'Persistence/CustomerRepository.cs',lines:560},
      {id:'AuditLogWriter',layer:'infra',group:'Persistence',file:'Persistence/AuditLogWriter.cs',lines:546},
      {id:'Identity',layer:'ext',label:'Identity service'},{id:'Payment',layer:'ext',label:'Payment service'}
    ],
    deps: [['OrdersController','OrderService'],['OrdersController','AuthService'],['OrdersController','OrderRepository'],['Program','OrderService'],
      ['OrderService','OrderRepository'],['OrderService','CustomerRepository'],['OrderService','AuditLogWriter'],['OrderService','PaymentClient'],
      ['AuthService','AuthClient'],['AuthClient','Identity'],['PaymentConsumer','PaymentClient'],['PaymentConsumer','OrderService'],['PaymentClient','Payment']]
  },
  endpoints: {
    desc: 'One row per action, built by reading each handler. Guard says how the permission and the tenant scope are checked.',
    guards: [{id:'none',label:'No check',tone:'bad'},{id:'any',label:'Any domain',tone:'bad'},{id:'late',label:'Checked after the write',tone:'warn'},{id:'global',label:'Global only',tone:'caution'},{id:'resource',label:'Resource domain',tone:'ok'},{id:'filtered',label:'Filtered by permitted domains',tone:'ok'}],
    rows: [
      {route:'GET /api/orders',action:'ListOrders',guard:'any',perm:'orders:view · null',finding:'H1'},
      {route:'GET /api/orders/{id}',action:'GetOrder',guard:'resource',perm:'orders:view · order.domain'},
      {route:'POST /api/orders',action:'CreateOrder',guard:'any',perm:'orders:create · null',finding:'H1'},
      {route:'PUT /api/orders/{id}',action:'UpdateOrder',guard:'any',perm:'orders:update · null',finding:'H1'},
      {route:'DELETE /api/orders/{id}',action:'DeleteOrder',guard:'late',perm:'orders:delete · order.domain'},
      {route:'POST /api/orders/resync',action:'ResyncAll',guard:'none',perm:'',finding:'C2'},
      {route:'consumer payment.events',action:'PaymentConsumer',file:'Messaging/PaymentConsumer.cs',line:40,guard:'global',perm:'system user',note:'No domain on the message',finding:'H2'},
      {route:'GET /api/customers',action:'ListCustomers',guard:'filtered',perm:'customers:view · permitted domains'}
    ]
  },
  compareColumns: ['reference-service','orders-service'],
  compare: [
    {topic:'Authentication',cells:['Gateway validates the token; service trusts the header','Header trusted, service reachable directly'],status:'wrong',finding:'C2'},
    {topic:'Identity outage',cells:['Upstream error, 503','Allows every :view permission'],status:'wrong',finding:'C1'},
    {topic:'Tenant scoping',cells:['Filter by permitted domains','Permission checked, rows not filtered'],status:'wrong',finding:'H1'},
    {topic:'Permission cache',cells:['None, or event-invalidated','2-minute memory cache'],status:'dev',finding:'M1'},
    {topic:'Payment contract',cells:['Proto copied unchanged, system-user header','Field numbers drift, no header'],status:'wrong',finding:'H2'},
    {topic:'Distributed lock',cells:['Token + Lua','Token + Lua'],status:'ok'},
    {topic:'Tests',cells:['A test project per service','None'],status:'dev',finding:'L1'},
    {topic:'Health checks',cells:['Readiness is an empty check','Not checked'],status:'na'}
  ],
  conventions: {
    desc: 'Rule by rule against the written standard. Counts come from the scan of this run.',
    metrics: [{label:'Methods over 60 lines',value:43},{label:'Methods over 40 lines',value:85}],
    rules: [
      {id:'R02',group:'Layers',rule:'Application depends only on Core',std:'Infrastructure implements ports; Application never references it.',here:'OrderService references PaymentClient directly.',status:'wrong',ev:[['Application/OrderService.cs',12]]},
      {id:'R05',group:'Layers',rule:'Composition root',std:'DI registered in Program and extension methods.',here:'Registered by hand, as the standard asks.',status:'ok'},
      {id:'R09',group:'Structure',rule:'Controllers are thin',std:'One request, one handler; permission check in the handler.',here:'Permission checks live in the controller.',status:'dev'},
      {id:'R14',group:'Size',rule:'Methods up to about 40 lines',std:'Split by phase.',here:'43 methods exceed 60 lines; worst is 331.',status:'dev',finding:'S1',ev:[['Persistence/OrderRepository.cs',24]]},
      {id:'R18',group:'Docs',rule:'Public members documented',std:'Summary on every public member.',here:'Not measured in this run.',status:'na'},
      {id:'R20',group:'Tests',rule:'A test project exists',std:'Test.<Service> next to the service.',here:'None.',status:'wrong',finding:'L1'}
    ],
    limits: {method:40, nesting:3},
    hotspots: [
      {name:'UpsertBatchAsync',file:'Persistence/OrderRepository.cs',line:24,lines:250,nesting:5,finding:'S1'},
      {name:'UpsertCustomersAsync',file:'Persistence/CustomerRepository.cs',line:23,lines:190,nesting:4,finding:'S1'},
      {name:'HandleAsync',file:'Messaging/PaymentConsumer.cs',line:280,lines:96,nesting:3,finding:'H2'},
      {name:'FlushAsync',file:'Persistence/AuditLogWriter.cs',line:190,lines:52,nesting:2}
    ],
    docDebt: [{area:'Api',missing:12,total:40},{area:'Application',missing:88,total:110},{area:'Infrastructure',missing:60,total:180}],
    roadmap: ['Turn the analyzers on as warnings and record the baseline','Split the two batch writers','Document the public contracts first']
  }
};
